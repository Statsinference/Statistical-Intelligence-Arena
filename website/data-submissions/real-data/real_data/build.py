"""Build source-only packages from reviewed dataset.py definitions."""

from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import tempfile

import pandas as pd
import pyarrow

from .load import DataPackage, check_package, table_summary
from .schema import DatasetDefinition, Field, normalize_table, read_csv_table
from .storage import DEFAULT_CACHE, DEFAULT_WAREHOUSE, download_source, file_info, sha256, write_json


def _field_metadata(field: Field) -> dict:
    result = {"name": field.name, "type": field.type, "description": field.description,
              "constraints": {"required": not field.nullable},
              "real_data": {"missing_values_in_source": list(field.missing_values)}}
    if field.unit:
        result["real_data"]["unit"] = field.unit
    if field.codes:
        result["constraints"]["enum"] = list(field.codes)
        result["real_data"]["codes"] = [{"value": key, "label": value} for key, value in field.codes.items()]
    return result


def _recipe(definition: DatasetDefinition, source_code: bytes) -> dict:
    modules = ("schema.py", "storage.py", "build.py", "load.py")
    return {
        "definition_sha256": hashlib.sha256(source_code).hexdigest(),
        "definition": asdict(definition),
        "builder_sha256": {name: sha256(Path(__file__).with_name(name)) for name in modules},
        "environment": {"python": platform.python_version(), "pandas": pd.__version__, "pyarrow": pyarrow.__version__},
    }


def _report(descriptor: dict) -> str:
    lines = [f"# {descriptor['title']}", "", f"Package version: `{descriptor['version']}`", "",
             f"Source: {descriptor['homepage']}", "", "## Checks", "",
             "Source files were read successfully; table columns, types, codes, required values and declared row counts pass.",
             "", "| Table | Rows | Columns | Missing cells | Repeated full rows beyond first |",
             "| --- | ---: | ---: | ---: | ---: |"]
    for resource in descriptor["resources"]:
        summary = resource["real_data"]["summary"]
        lines.append(f"| {resource['name']} | {summary['rows']} | {summary['columns']} | "
                     f"{sum(summary['missing_values'].values())} | {summary['duplicate_rows']} |")
    lines += ["", "Rows and source column order are retained. `_record_id` is the one-based source record position within each table and package version.",
              "Repeated full rows are counted and retained.", "", "## Source notes", ""]
    lines += [f"- {note}" for note in descriptor["real_data"]["notes"]]
    return "\n".join(lines) + "\n"


def build_dataset(definition_path: str | Path, *, warehouse: str | Path = DEFAULT_WAREHOUSE,
                  cache_dir: str | Path = DEFAULT_CACHE, offline: bool = False) -> DataPackage:
    """Execute a trusted local definition; publish a checked version atomically."""
    definition_path = Path(definition_path).resolve()
    source_code = definition_path.read_bytes()
    namespace = {"__file__": str(definition_path), "__name__": "_real_data_definition"}
    exec(compile(source_code, str(definition_path), "exec"), namespace)
    definition = namespace.get("DATASET")
    if not isinstance(definition, DatasetDefinition):
        raise ValueError("dataset.py must export DATASET: DatasetDefinition")
    recipe = _recipe(definition, source_code)
    destination = Path(warehouse).resolve() / definition.dataset_id / definition.version
    if destination.exists():
        existing = DataPackage(destination)
        existing_recipe = {key: value for key, value in existing.provenance["recipe"].items() if key != "source_files"}
        # JSON stores tuples as lists, so compare their canonical serialized forms.
        if json.dumps(existing_recipe, sort_keys=True) != json.dumps(recipe, sort_keys=True):
            raise FileExistsError(f"Package version {definition.version} already exists with a different recipe. "
                                  "Use a new version or a different warehouse.")
        return existing
    paths = {source.name: download_source(source, dataset_id=definition.dataset_id,
                                         version=definition.version,
                                         cache_dir=Path(cache_dir).resolve(), offline=offline)
             for source in definition.downloads}
    downloads = [{"name": source.name, "url": source.url, **file_info(paths[source.name])}
                 for source in definition.downloads]
    recipe["source_files"] = downloads
    fingerprint = hashlib.sha256(json.dumps(recipe, sort_keys=True).encode()).hexdigest()
    reader = namespace.get("read_tables")
    raw_tables = reader(paths) if reader else {spec.name: read_csv_table(paths, spec) for spec in definition.tables}
    if set(raw_tables) != {table.name for table in definition.tables}:
        raise ValueError("read_tables must return exactly the declared table names")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".build-", dir=destination.parent) as temporary:
        output = Path(temporary) / "package"
        (output / "tables").mkdir(parents=True)
        resources = []
        for spec in definition.tables:
            frame = normalize_table(raw_tables[spec.name], spec)
            relative = f"tables/{spec.name}.parquet"
            frame.to_parquet(output / relative, index=False, engine="pyarrow", compression="zstd")
            record_id = _field_metadata(Field("_record_id", "integer", "One-based source record position within this table and package version; not an entity identifier."))
            resources.append({
                "name": spec.name, "path": relative, "format": "parquet", "description": spec.description,
                "schema": {"fields": [record_id] + [_field_metadata(field) for field in spec.fields],
                           "primaryKey": "_record_id"},
                "real_data": {"source_file": spec.source_file, "archive_member": spec.archive_member,
                              "summary": table_summary(frame)},
            })
        descriptor = {
            "name": definition.dataset_id, "version": definition.version, "title": definition.title,
            "description": definition.description, "homepage": definition.homepage,
            "licenses": [{"name": definition.license, "path": definition.license_url}],
            "sources": [{"title": definition.citation, "path": definition.homepage}],
            "resources": resources,
            "real_data": {"schema_version": 1, "kind": "source", "notes": list(definition.notes),
                          "download_description": definition.download_description},
        }
        write_json(output / "datapackage.json", descriptor)
        (output / "report.md").write_text(_report(descriptor), encoding="utf-8")
        filenames = ["datapackage.json", "report.md"] + [resource["path"] for resource in resources]
        write_json(output / "build.json", {
            "schema_version": 1, "built_at": datetime.now(timezone.utc).isoformat(),
            "recipe_sha256": fingerprint, "recipe": recipe,
            "definition_source": source_code.decode("utf-8"),
            "downloads": downloads,
            "files": {name: file_info(output / name) for name in filenames},
        })
        check_package(output)
        output.rename(destination)
    return DataPackage(destination)
