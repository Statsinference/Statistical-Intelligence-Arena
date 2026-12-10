"""Source definitions and loss-aware conversion of raw CSV fields."""

from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
import csv
import io
import math
from pathlib import Path
import re
from typing import Mapping
import zipfile

import pandas as pd


def safe_name(value: str) -> str:
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", value):
        raise ValueError(f"Invalid name: {value!r}")
    return value


@dataclass(frozen=True)
class Field:
    name: str
    type: str
    description: str
    unit: str | None = None
    codes: Mapping[int | str, str] = field(default_factory=dict)
    nullable: bool = False
    missing_values: tuple[str, ...] = ()

    def __post_init__(self):
        if self.type not in {"integer", "number", "string"}:
            raise ValueError(f"Unsupported field type: {self.type}")
        if not self.name or not self.description:
            raise ValueError("Fields need a name and description")


@dataclass(frozen=True)
class TableSpec:
    name: str
    source_file: str
    description: str
    fields: tuple[Field, ...]
    archive_member: str | None = None
    delimiter: str = ","
    encoding: str = "utf-8-sig"
    expected_rows: int | None = None

    def __post_init__(self):
        safe_name(self.name)
        names = [f.name for f in self.fields]
        if "_record_id" in names:
            raise ValueError("_record_id is reserved for the source record position")
        if not names or len(set(names)) != len(names):
            raise ValueError("Table columns must be nonempty and unique")


@dataclass(frozen=True)
class Download:
    name: str
    url: str

    def __post_init__(self):
        if Path(self.name).name != self.name or self.name in {"", ".", ".."}:
            raise ValueError("Download name must be a filename")
        if not self.url.startswith(("https://", "http://")):
            raise ValueError("Download URL must use HTTP(S)")


@dataclass(frozen=True)
class DatasetDefinition:
    dataset_id: str
    version: str
    title: str
    description: str
    homepage: str
    license: str
    license_url: str
    citation: str
    download_description: str
    downloads: tuple[Download, ...]
    tables: tuple[TableSpec, ...]
    notes: tuple[str, ...] = ()

    def __post_init__(self):
        safe_name(self.dataset_id)
        if not re.fullmatch(r"\d+\.\d+\.\d+", self.version):
            raise ValueError("version must have the form major.minor.patch")
        for label, items in (("downloads", self.downloads), ("tables", self.tables)):
            names = [item.name for item in items]
            if not names or len(set(names)) != len(names):
                raise ValueError(f"{label} must have unique names and be nonempty")
        for table in self.tables:
            if table.source_file not in {d.name for d in self.downloads}:
                raise ValueError(f"Unknown source_file: {table.source_file}")


def read_csv_table(paths: Mapping[str, Path], spec: TableSpec) -> pd.DataFrame:
    """Read literal cells; missing markers are interpreted only by normalize_table."""
    path = paths[spec.source_file]
    if spec.archive_member:
        with zipfile.ZipFile(path) as archive:
            if archive.namelist().count(spec.archive_member) != 1:
                raise ValueError(f"Expected one archive member: {spec.archive_member}")
            contents = archive.read(spec.archive_member).decode(spec.encoding)
    else:
        contents = path.read_bytes().decode(spec.encoding)
    rows = csv.reader(io.StringIO(contents, newline=""), delimiter=spec.delimiter, strict=True)
    header = next(rows, [])
    if not header or len(set(header)) != len(header):
        raise ValueError("CSV columns must be nonempty and unique")
    records = []
    for line, row in enumerate(rows, start=2):
        if len(row) != len(header):
            raise ValueError(f"CSV record {line} has {len(row)} cells; expected {len(header)}")
        records.append(row)
    return pd.DataFrame(records, columns=header, dtype="string")


def _convert(value, spec: Field):
    if pd.isna(value) or (isinstance(value, str) and value in spec.missing_values):
        if not spec.nullable:
            raise ValueError(f"{spec.name}: missing value is not allowed")
        return pd.NA
    try:
        if spec.type in {"integer", "number"}:
            token = str(value).strip()
            if not re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?", token):
                raise ValueError("expected a decimal numeric token")
            number = Decimal(token)
        if spec.type == "integer":
            if not number.is_finite() or number != number.to_integral_value():
                raise ValueError("expected a finite integer")
            if not -(2**63) <= number < 2**63:
                raise ValueError("integer exceeds int64")
            result = int(number)
        elif spec.type == "number":
            result = float(value)
            if not math.isfinite(result):
                raise ValueError("expected a finite number")
            if Decimal(str(result)) != number:
                raise ValueError("float64 precision would change the source decimal value")
        else:
            result = str(value)
        if spec.codes and result not in spec.codes:
            raise ValueError("value is outside the declared codes")
        return result
    except (ValueError, TypeError, InvalidOperation, OverflowError) as exc:
        raise ValueError(f"{spec.name}: invalid {spec.type} value {value!r}: {exc}") from exc


def normalize_table(raw: pd.DataFrame, spec: TableSpec) -> pd.DataFrame:
    """Preserve all rows and source columns; add a version-scoped record position."""
    expected = [f.name for f in spec.fields]
    if list(raw.columns) != expected:
        raise ValueError(f"{spec.name}: columns must be exactly {expected}, got {list(raw.columns)}")
    if spec.expected_rows is not None and len(raw) != spec.expected_rows:
        raise ValueError(f"{spec.name}: expected {spec.expected_rows} rows, got {len(raw)}")
    result = pd.DataFrame({"_record_id": pd.array(range(1, len(raw) + 1), dtype="Int64")})
    dtypes = {"integer": "Int64", "number": "Float64", "string": "string"}
    for f in spec.fields:
        result[f.name] = pd.array([_convert(value, f) for value in raw[f.name]], dtype=dtypes[f.type])
    return result
