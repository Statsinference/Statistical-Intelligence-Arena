# Real-data source packages

`dataset.py` declares source downloads, table schemas and a reader. `real_data` downloads the files, validates their tables, builds a versioned package and provides a common loading API.

To contribute a dataset, follow the [collection guide](../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md). This page covers using and maintaining the shared tool.

## Try the heart-failure package

Use a Python environment that meets the [package requirements](../pyproject.toml). Below, `python` means that environment's interpreter. Run commands and Python examples from the **repository root**.

```text
python -m pip install -e website/data-submissions/real-data

python -m real_data build website/data-submissions/real-data/submissions/heart-failure-clinical-records-uci-519/dataset.py

python -m real_data check website/data-submissions/real-data/data-warehouse/heart-failure-clinical-records-uci-519/1.0.0

python -m real_data inspect heart-failure-clinical-records-uci-519 --version 1.0.0
```

`build` downloads the UCI source and validates the tables; `check` verifies the saved package; `inspect` prints its summary. The result is a `records` table with **299 rows and 14 columns**: all 13 source columns plus `_record_id`. See the [filled example](../EXAMPLE.md) for the source-to-table mapping and expected preview.

## Load tables and metadata

```python
from real_data import load_dataset

data = load_dataset("heart-failure-clinical-records-uci-519", version="1.0.0")
records = data.table("records")
print(data.describe())
print(data.table_names)
print(records[["age", "ejection_fraction", "serum_creatinine", "time", "DEATH_EVENT"]].head())

fields = data.metadata["resources"][0]["schema"]["fields"]
print(fields)  # Names, types, meanings, units and code labels
```

`load_dataset` checks an existing local package without downloading or executing `dataset.py`. `table_names` lists its tables, and `table(name)` returns a fresh pandas DataFrame. `metadata` holds the source and field descriptions; `provenance` holds the build record. The package version here is the one declared in `dataset.py`.

## Files and responsibilities

```text
website/data-submissions/real-data/
├── real_data/                        # Shared Python package
├── pyproject.toml                    # Installation and dependencies
├── submissions/<dataset-id>/
│   ├── <dataset-id>.md                # Maintained proposal
│   └── dataset.py                    # Maintained source definition
├── raw-cache/<dataset-id>/<version>/ # Generated downloads and cache records; Git-ignored
└── data-warehouse/<dataset-id>/<version>/  # Generated locally; Git-ignored
    ├── datapackage.json               # Dataset identity and table/field dictionary
    ├── build.json                     # Definition snapshot, hashes and software versions
    ├── report.md                      # Checks and source notes
    └── tables/
        └── records.parquet            # Typed records with compression
```

**Maintain the proposal and `dataset.py`.** The proposal records source evidence and interpretation; the definition holds download details, schemas and parsing code. The builder generates the cache, Parquet tables, metadata and report. The two generated directories shown above are ignored by Git.

## Data rules

- **Retain observations.** The builder preserves the reader's rows and columns, counts full-row duplicates and adds `_record_id` as a one-based position within each table and package version. Source readers should retain repeated measurements and document any transformation in the proposal.
- **Keep table relationships explicit.** `read_tables(paths)` returns one DataFrame per declared `TableSpec.name`. Preserve source identifiers and describe linking keys in the proposal. Entity uniqueness and cross-table links require separate review; `_record_id` is a record position.
- **Declare types and missing markers.** Supported types are `integer` (nullable int64), `number` (nullable float64) and `string`. The CSV helper reads cells as strings; the builder applies declared missing markers and allows missing values where `nullable=True`. It checks column names and order, types, category codes and any declared row counts. Numeric values must fit the type and retain their decimal value through conversion; excessive precision or underflow fails the build.
- **Review the reader.** `build` executes `dataset.py`. Review its parsing against the source, including units, coding and timing conventions. The contribution precheck checks syntax and declarations without executing that file or downloading data.

Parquet stores the declared types and missing values. The cache retains the original file bytes. In JSON metadata, `fields`, `type` and `constraints` describe the table schema; project-specific information is under `real_data`.

## Caching and versions

With the editable installation above, the default cache and warehouse stay under `website/data-submissions/real-data/`, regardless of the working directory. Relative paths passed to commands still resolve from the current directory. Repeating an unchanged build reuses the checked package.

Use `--offline` to build from cached downloads, `--warehouse` to choose a package location and `--cache-dir` to choose a download cache. After the first build, this command rebuilds into a separate, Git-ignored warehouse without downloading:

```text
python -m real_data build website/data-submissions/real-data/submissions/heart-failure-clinical-records-uci-519/dataset.py --warehouse website/data-submissions/real-data/data-warehouse/offline-example --offline
```

To inspect or load a package in that location, pass the same `--warehouse` to `inspect`, or `warehouse="website/data-submissions/real-data/data-warehouse/offline-example"` to `load_dataset`.

The first download rejects empty files and checks the response length when the provider supplies it. The reader and schema checks validate the data contents. The builder automatically records file sizes and hashes to detect later cache damage; contributors do not calculate or fill in hashes. Remove a damaged cached download and rebuild to download it again.

Each package version has its own cache, keyed by download name and URL. A new version downloads its sources again. Prefer provider release URLs: a new download can contain changed values that still pass the same schema and row-count checks.

Existing package versions are not overwritten. A changed definition, builder or recorded Python/dependency version requires a new version or a separate warehouse. `build.json` records those inputs and software versions, plus source and output hashes. Checks verify package integrity and metadata consistency; a new build becomes available only after validation succeeds.

## Tests

```text
python -m pip install -e "website/data-submissions/real-data[test]"
python -m pytest website/data-submissions/real-data/real_data/tests -q
```

The default suite uses temporary files and a local HTTP server. It covers multiple tables, repeated records, missing markers, numeric conversion, caching, version conflicts and damaged files without external downloads.

To test a fresh UCI download as well, run this Python code in the same environment from the repository root:

```python
import os
import subprocess
import sys

subprocess.run(
    [sys.executable, "-m", "pytest", "website/data-submissions/real-data/real_data/tests", "-q"],
    env={**os.environ, "REAL_DATA_NETWORK_TESTS": "1"},
    check=True,
)
```

The additional source test starts with only the proposal and `dataset.py`, then compares every built value and row position with the downloaded CSV.
