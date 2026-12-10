"""Source downloads with automatic cache records and JSON/file helpers."""

import hashlib
import json
from pathlib import Path
import tempfile
from urllib.request import Request, urlopen

from .schema import Download


TRACK_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CACHE = TRACK_ROOT / "raw-cache"
DEFAULT_WAREHOUSE = TRACK_ROOT / "data-warehouse"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def file_info(path: Path) -> dict:
    return {"sha256": sha256(path), "bytes": path.stat().st_size}


def write_json(path: Path, value: dict):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def package_file(root: Path, relative: str) -> Path:
    path = Path(relative)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise ValueError(f"Invalid package path: {relative!r}")
    resolved = (root / path).resolve()
    if not resolved.is_relative_to(root.resolve()):
        raise ValueError(f"Package path escapes its directory: {relative!r}")
    return resolved


def verify_file(path: Path, expected: dict):
    if not path.is_file():
        raise ValueError(f"Package/cache file missing: {path}")
    if sha256(path) != expected["sha256"]:
        raise ValueError(f"SHA-256 mismatch: {path}")
    if "bytes" in expected and path.stat().st_size != expected["bytes"]:
        raise ValueError(f"Byte size mismatch: {path}")


def download_source(source: Download, *, dataset_id: str, version: str, cache_dir: Path, offline: bool) -> Path:
    key = hashlib.sha256(json.dumps([source.name, source.url]).encode()).hexdigest()
    destination = cache_dir / dataset_id / version / key / source.name
    record_path = destination.with_name(source.name + ".metadata.json")
    if destination.exists():
        try:
            record = json.loads(record_path.read_text(encoding="utf-8"))
            if record["url"] != source.url or record["name"] != source.name:
                raise ValueError(f"Cache record does not match the download: {record_path}")
            verify_file(destination, record)
        except (OSError, KeyError, TypeError, json.JSONDecodeError) as exc:
            raise ValueError(f"Cache record missing or invalid: {record_path}. "
                             "Remove this cached download and rebuild to download it again.") from exc
        return destination
    if offline:
        raise FileNotFoundError(f"Cache miss: {destination}. Run build without --offline to download it.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        request = Request(source.url, headers={"User-Agent": "Statistical-Intelligence-Arena/real_data"})
        with urlopen(request, timeout=45) as response, tempfile.NamedTemporaryFile(
            dir=destination.parent, prefix=".download-", delete=False,
        ) as stream:
            temporary = Path(stream.name)
            expected_size = response.headers.get("Content-Length")
            while chunk := response.read(1024 * 1024):
                stream.write(chunk)
        info = file_info(temporary)
        if info["bytes"] == 0:
            raise ValueError(f"Empty download: {source.url}")
        if expected_size is not None and info["bytes"] != int(expected_size):
            raise ValueError(f"Incomplete download: expected {expected_size} bytes, got {info['bytes']}")
        temporary.replace(destination)
        write_json(record_path, {"name": source.name, "url": source.url, **info})
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return destination
