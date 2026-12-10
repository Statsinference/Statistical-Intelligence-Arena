"""Exercise HTTP download, cache, package integrity, and independent loading."""

from functools import partial
import hashlib
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import threading
import subprocess
import sys
import zipfile

import pytest

from real_data import build_dataset, check_package, load_dataset


@pytest.fixture
def source(tmp_path):
    webroot = tmp_path / "web"
    webroot.mkdir()
    archive = webroot / "source.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("records.csv", "age,person\n60.667,001\n75,002\n75,002\n")
        z.writestr("visits.csv", "person,day\n001,1\n001,2\n002,1\n")
    requests = []

    class Handler(SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            requests.append(self.path)
            super().do_GET()

    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(webroot)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    definition = tmp_path / "dataset.py"
    definition.write_text(f'''
from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

DATASET = DatasetDefinition(
    dataset_id="tiny-source", version="1.0.0", title="Tiny source",
    description="Repeated observations retained.", homepage="https://example.org/data",
    license="CC0-1.0", license_url="https://creativecommons.org/publicdomain/zero/1.0/",
    citation="Fixture", download_description="Download the source archive.",
    downloads=(Download("source.zip", "http://127.0.0.1:{server.server_port}/source.zip"),),
    tables=(
        TableSpec("records", "source.zip", "One observation", (
            Field("age", "number", "Age", unit="years"),
            Field("person", "string", "Source person ID"),
        ), archive_member="records.csv", expected_rows=3),
        TableSpec("visits", "source.zip", "One visit; person refers to records.person", (
            Field("person", "string", "Source person ID"),
            Field("day", "integer", "Day", unit="days"),
        ), archive_member="visits.csv", expected_rows=3),
    ),
)

def read_tables(paths):
    return {{table.name: read_csv_table(paths, table) for table in DATASET.tables}}
''', encoding="utf-8")
    yield {"definition": definition, "requests": requests, "digest": digest,
           "archive": archive, "cache": tmp_path / "cache", "warehouse": tmp_path / "warehouse"}
    server.shutdown()
    server.server_close()
    thread.join()


def build(source, **kwargs):
    return build_dataset(source["definition"], warehouse=source["warehouse"], cache_dir=source["cache"], **kwargs)


def test_download_build_and_load_without_definition_or_network(source):
    package = build(source)
    assert source["requests"] == ["/source.zip"]
    assert package.provenance["downloads"][0]["sha256"] == source["digest"]
    assert "sha256" not in package.provenance["recipe"]["definition"]["downloads"][0]
    assert package.table_names == ("records", "visits")
    assert package.table("records").to_dict("list") == {
        "_record_id": [1, 2, 3], "age": [60.667, 75.0, 75.0], "person": ["001", "002", "002"],
    }
    assert package.table("visits")["person"].tolist() == ["001", "001", "002"]
    report = check_package(package.path)
    assert report["tables"]["records"]["duplicate_rows"] == 1
    assert report["tables"]["records"]["rows"] == 3
    source["definition"].unlink()
    loaded = load_dataset("tiny-source", version="1.0.0", warehouse=source["warehouse"])
    assert loaded.table("records").equals(package.table("records"))
    assert "Tiny source" in loaded.describe()
    assert source["requests"] == ["/source.zip"]


def test_repeat_build_reuses_immutable_package_and_cache_builds_offline(source, tmp_path):
    first = build(source)
    original = (first.path / "build.json").read_bytes()
    assert build(source).path == first.path
    assert (first.path / "build.json").read_bytes() == original
    second = build_dataset(source["definition"], warehouse=tmp_path / "another", cache_dir=source["cache"], offline=True)
    assert first.table("records").equals(second.table("records"))
    assert source["requests"] == ["/source.zip"]


def test_offline_cache_miss_is_actionable_and_writes_no_package(source):
    with pytest.raises(FileNotFoundError, match="[Cc]ache"):
        build(source, offline=True)
    assert not (source["warehouse"] / "tiny-source" / "1.0.0").exists()
    assert source["requests"] == []


def test_download_with_unexpected_columns_is_rejected(source):
    with zipfile.ZipFile(source["archive"], "w") as archive:
        archive.writestr("records.csv", "age\n60.667\n75\n75\n")
        archive.writestr("visits.csv", "person,day\n001,1\n001,2\n002,1\n")
    with pytest.raises(ValueError, match="columns"):
        build(source)
    assert not (source["warehouse"] / "tiny-source" / "1.0.0").exists()


def test_empty_download_is_rejected_before_caching(source):
    source["archive"].write_bytes(b"")
    with pytest.raises(ValueError, match="[Ee]mpty download"):
        build(source)
    assert not list(source["cache"].rglob("source.zip"))
    assert not (source["warehouse"] / "tiny-source" / "1.0.0").exists()


def test_new_version_downloads_again_and_preserves_the_previous_package(source):
    first = build(source)
    with zipfile.ZipFile(source["archive"], "w") as archive:
        archive.writestr("records.csv", "age,person\n61,001\n75,002\n75,002\n")
        archive.writestr("visits.csv", "person,day\n001,1\n001,2\n002,1\n")
    definition = source["definition"]
    definition.write_text(definition.read_text().replace('version="1.0.0"', 'version="1.0.1"'))
    second = build(source)
    assert source["requests"] == ["/source.zip", "/source.zip"]
    assert first.table("records")["age"].tolist() == [60.667, 75, 75]
    assert second.table("records")["age"].tolist() == [61, 75, 75]
    assert first.provenance["downloads"] != second.provenance["downloads"]


def test_cache_without_its_automatic_record_is_not_trusted(source, tmp_path):
    build(source)
    next(source["cache"].rglob("source.zip.metadata.json")).unlink()
    with pytest.raises(ValueError, match="[Cc]ache record"):
        build_dataset(source["definition"], warehouse=tmp_path / "new", cache_dir=source["cache"], offline=True)


def test_recorded_source_digest_cannot_change_independently_of_the_recipe(source):
    package = build(source)
    manifest_path = package.path / "build.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["downloads"][0]["sha256"] = "0" * 64
    manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="download"):
        check_package(package.path)


def test_corrupt_cache_cannot_build_offline(source, tmp_path):
    build(source)
    cached = next(source["cache"].rglob("source.zip"))
    cached.write_bytes(b"broken")
    with pytest.raises(ValueError, match="SHA-256"):
        build_dataset(source["definition"], warehouse=tmp_path / "new", cache_dir=source["cache"], offline=True)


def test_changed_definition_requires_a_new_version(source):
    package = build(source)
    before = (package.path / "datapackage.json").read_bytes()
    definition = source["definition"]
    definition.write_text(definition.read_text().replace("Tiny source", "Changed description"))
    with pytest.raises(FileExistsError, match="version"):
        build(source)
    assert (package.path / "datapackage.json").read_bytes() == before


@pytest.mark.parametrize("filename", ["tables/records.parquet", "datapackage.json", "report.md"])
def test_corrupt_package_is_rejected_on_check_and_load(source, filename):
    package = build(source)
    (package.path / filename).write_bytes(b"corrupt")
    with pytest.raises(ValueError, match="SHA-256"):
        check_package(package.path)
    with pytest.raises(ValueError, match="SHA-256"):
        load_dataset("tiny-source", version="1.0.0", warehouse=source["warehouse"])


def test_invalid_data_leaves_no_partial_version(source):
    definition = source["definition"]
    definition.write_text(definition.read_text().replace("expected_rows=3", "expected_rows=99"))
    with pytest.raises(ValueError, match="rows"):
        build(source)
    assert not (source["warehouse"] / "tiny-source" / "1.0.0").exists()
    assert not list(source["warehouse"].rglob("*.parquet"))


def test_wrong_read_hook_table_names_are_not_silently_dropped(source):
    with source["definition"].open("a") as stream:
        stream.write('\ndef read_tables(paths):\n    return {}\n')
    with pytest.raises(ValueError, match="table names"):
        build(source)


def test_package_paths_cannot_escape_the_package(source):
    package = build(source)
    manifest_path = package.path / "build.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["files"]["../outside"] = {"sha256": "0" * 64, "bytes": 0}
    manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="path"):
        check_package(package.path)


def test_cli_build_check_and_inspect(source):
    command = [sys.executable, "-m", "real_data"]
    result = subprocess.run(command + ["build", str(source["definition"]), "--warehouse", str(source["warehouse"]),
                                      "--cache-dir", str(source["cache"])], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    path = source["warehouse"] / "tiny-source" / "1.0.0"
    result = subprocess.run(command + ["check", str(path)], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["tables"]["records"]["rows"] == 3
    result = subprocess.run(command + ["inspect", "tiny-source", "--version", "1.0.0", "--warehouse", str(source["warehouse"])],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert "Tiny source" in result.stdout
    assert source["requests"] == ["/source.zip"]


@pytest.mark.parametrize("field,replacement,message", [
    ("recipe", {}, "recipe"),
    ("definition_source", "unrelated source", "definition"),
    ("downloads", [], "download"),
])
def test_corrupt_build_provenance_is_rejected(source, field, replacement, message):
    package = build(source)
    path = package.path / "build.json"
    manifest = json.loads(path.read_text())
    manifest[field] = replacement
    path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match=message):
        check_package(package.path)
    with pytest.raises(ValueError, match=message):
        load_dataset("tiny-source", version="1.0.0", warehouse=source["warehouse"])


def test_package_identity_must_agree_with_its_build_recipe(source):
    package = build(source)
    path = package.path / "build.json"
    manifest = json.loads(path.read_text())
    manifest["recipe"]["definition"]["dataset_id"] = "different-source"
    manifest["recipe_sha256"] = hashlib.sha256(json.dumps(manifest["recipe"], sort_keys=True).encode()).hexdigest()
    path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="identity"):
        check_package(package.path)


def test_installed_cli_from_another_directory_uses_the_track_warehouse(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "real_data", "inspect", "missing-test-dataset", "--version", "1.0.0"],
        cwd=tmp_path, capture_output=True, text=True,
    )
    assert result.returncode == 1
    assert "website/data-submissions/real-data/data-warehouse/missing-test-dataset/1.0.0" in result.stderr
    assert not (tmp_path / "data-warehouse").exists()
