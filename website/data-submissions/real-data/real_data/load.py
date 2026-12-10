"""Check and load standardized packages without executing dataset definitions."""

import hashlib
import json
from pathlib import Path
import re

import numpy as np
import pandas as pd

from .schema import safe_name
from .storage import DEFAULT_WAREHOUSE, package_file, verify_file


def table_summary(frame: pd.DataFrame) -> dict:
    return {
        "rows": len(frame),
        "columns": len(frame.columns),
        "missing_values": {name: int(frame[name].isna().sum()) for name in frame},
        "duplicate_rows": int(frame.drop(columns="_record_id").duplicated().sum()),
    }


def _validate_table(frame: pd.DataFrame, resource: dict) -> dict:
    fields = resource["schema"]["fields"]
    if list(frame.columns) != [f["name"] for f in fields]:
        raise ValueError(f"{resource['name']}: columns differ from metadata")
    ids = frame.get("_record_id")
    if ids is None or ids.isna().any() or ids.tolist() != list(range(1, len(frame) + 1)):
        raise ValueError(f"{resource['name']}: invalid _record_id sequence")
    checks = {"integer": pd.api.types.is_integer_dtype, "number": pd.api.types.is_float_dtype,
              "string": pd.api.types.is_string_dtype}
    for field in fields:
        series = frame[field["name"]]
        field_type = field["type"]
        if field_type not in checks or not checks[field_type](series.dtype):
            raise ValueError(f"{field['name']}: dtype disagrees with schema")
        constraints = field.get("constraints", {})
        if constraints.get("required") and series.isna().any():
            raise ValueError(f"{field['name']}: missing value is not allowed")
        if "enum" in constraints and not series.dropna().isin(constraints["enum"]).all():
            raise ValueError(f"{field['name']}: unexpected category")
        if field_type == "number" and not np.isfinite(series.dropna().to_numpy(dtype=float)).all():
            raise ValueError(f"{field['name']}: nonfinite value")
    summary = table_summary(frame)
    if summary != resource["real_data"]["summary"]:
        raise ValueError(f"{resource['name']}: observed table summary differs from metadata")
    return summary


def _metadata(path: Path) -> tuple[dict, dict]:
    try:
        provenance = json.loads((path / "build.json").read_text(encoding="utf-8"))
        if provenance["schema_version"] != 1:
            raise ValueError("Unsupported build schema_version")
        recipe = provenance["recipe"]
        fingerprint = hashlib.sha256(json.dumps(recipe, sort_keys=True).encode()).hexdigest()
        if fingerprint != provenance["recipe_sha256"]:
            raise ValueError("Build recipe SHA-256 mismatch")
        definition_digest = hashlib.sha256(provenance["definition_source"].encode("utf-8")).hexdigest()
        if definition_digest != recipe["definition_sha256"]:
            raise ValueError("Build definition source SHA-256 mismatch")
        declared_sources = [{key: item[key] for key in ("name", "url")}
                            for item in recipe["definition"]["downloads"]]
        recorded_sources = [{key: item[key] for key in ("name", "url")}
                            for item in provenance["downloads"]]
        if declared_sources != recorded_sources:
            raise ValueError("Build download records disagree with source definitions")
        if "source_files" in recipe:
            expected_downloads = recipe["source_files"]
            recorded_downloads = provenance["downloads"]
        else:
            # Read packages built before source records became automatic.
            expected_downloads = recipe["definition"]["downloads"]
            recorded_downloads = [{key: item[key] for key in ("name", "url", "sha256")}
                                  for item in provenance["downloads"]]
        if recorded_downloads != expected_downloads:
            raise ValueError("Build download records disagree with the build recipe")
        files = provenance["files"]
        for required in ("datapackage.json", "report.md"):
            if required not in files:
                raise ValueError(f"Missing integrity entry: {required}")
        for name, expected in files.items():
            verify_file(package_file(path, name), expected)
        descriptor = json.loads((path / "datapackage.json").read_text(encoding="utf-8"))
        if descriptor["real_data"]["schema_version"] != 1:
            raise ValueError("Unsupported package schema_version")
        safe_name(descriptor["name"])
        if not re.fullmatch(r"\d+\.\d+\.\d+", descriptor["version"]):
            raise ValueError("Invalid package version")
        if (descriptor["name"] != recipe["definition"]["dataset_id"]
                or descriptor["version"] != recipe["definition"]["version"]):
            raise ValueError("Package identity disagrees with build recipe")
        resources = descriptor["resources"]
        names = [safe_name(r["name"]) for r in resources]
        if not names or len(set(names)) != len(names):
            raise ValueError("Package table names must be unique and nonempty")
        for resource in resources:
            if resource["path"] not in files:
                raise ValueError(f"Missing integrity entry: {resource['path']}")
        return descriptor, provenance
    except (OSError, KeyError, TypeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Invalid package metadata in {path}: {exc}") from exc


def check_package(path: str | Path) -> dict:
    """Verify stored file hashes, table schemas, record positions and observed counts."""
    path = Path(path)
    descriptor, _ = _metadata(path)
    tables = {}
    for resource in descriptor["resources"]:
        frame = pd.read_parquet(package_file(path, resource["path"]))
        tables[resource["name"]] = _validate_table(frame, resource)
    return {"dataset_id": descriptor["name"], "version": descriptor["version"], "tables": tables}


class DataPackage:
    """A checked local package. Each table read returns a fresh DataFrame."""

    def __init__(self, path: str | Path):
        self.path = Path(path).resolve()
        self.checks = check_package(self.path)
        self.metadata, self.provenance = _metadata(self.path)

    @property
    def table_names(self) -> tuple[str, ...]:
        return tuple(r["name"] for r in self.metadata["resources"])

    def table(self, name: str | None = None) -> pd.DataFrame:
        if name is None:
            if len(self.table_names) != 1:
                raise ValueError(f"Specify one table: {self.table_names}")
            name = self.table_names[0]
        for resource in self.metadata["resources"]:
            if resource["name"] == name:
                path = package_file(self.path, resource["path"])
                verify_file(path, self.provenance["files"][resource["path"]])
                frame = pd.read_parquet(path)
                _validate_table(frame, resource)
                return frame
        raise KeyError(f"Unknown table {name!r}; available: {self.table_names}")

    def describe(self) -> str:
        lines = [f"{self.metadata['title']} ({self.metadata['name']} / {self.metadata['version']})",
                 self.metadata["description"]]
        for name, summary in self.checks["tables"].items():
            lines.append(f"{name}: {summary['rows']} rows × {summary['columns']} columns; "
                         f"{summary['duplicate_rows']} repeated full rows retained")
        return "\n".join(lines)


def load_dataset(dataset_id: str, *, version: str, warehouse: str | Path = DEFAULT_WAREHOUSE) -> DataPackage:
    safe_name(dataset_id)
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("version must have the form major.minor.patch")
    package = DataPackage(Path(warehouse) / dataset_id / version)
    if package.metadata["name"] != dataset_id or package.metadata["version"] != version:
        raise ValueError("Requested dataset/version does not match package metadata")
    return package
