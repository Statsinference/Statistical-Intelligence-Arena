# Contribute a real dataset

**One dataset per PR, in one folder: a Markdown proposal and `dataset.py`.**

[Proposal template](../../website/data-submissions/real-data/TEMPLATE.md) · [Python template](../../website/data-submissions/real-data/DATASET_TEMPLATE.py) · [Complete heart-failure example](../../website/data-submissions/real-data/EXAMPLE.md)

## 1. Inspect the source and prepare the two files

Download and inspect the original provider's files, and read the accompanying documentation and reuse terms. Identify the tables, what each row represents, identifiers and missing-value codes before defining the schema.

Create a folder under `website/data-submissions/real-data/submissions/`. Choose a stable dataset ID using lowercase letters, digits and hyphens:

```text
website/data-submissions/real-data/submissions/<dataset-id>/
├── <dataset-id>.md
└── dataset.py
```

| File | Prepare it by | Purpose |
| --- | --- | --- |
| **`<dataset-id>.md`** | Copy the [proposal template](../../website/data-submissions/real-data/TEMPLATE.md) | Explain the collection, contents, interpretation and sharing terms, with evidence. |
| **`dataset.py`** | Copy the [Python template](../../website/data-submissions/real-data/DATASET_TEMPLATE.py) | Declare the source download and table schema, and implement how the original files are read. |

The folder name, Markdown filename and `DATASET.dataset_id` must match. **Submit only these two source files.** Keep original downloads in `raw-cache/` and generated packages in `data-warehouse/`, both under `website/data-submissions/real-data/` and ignored by Git.

## 2. Write the Markdown proposal

Follow the [proposal template](../../website/data-submissions/real-data/TEMPLATE.md), keeping its **four level-two headings exactly as written** and replacing every TODO prompt. The table below summarizes each section; the template provides the individual prompts.

| Section | Required content |
| --- | --- |
| **Dataset overview** | What the data record, their research value and your connection to the contribution. Show the first five source records in file order; identify any selected columns. |
| **Origin and collection** | Original study, provider, version and coverage; observed units and collection design. Explain sampling, assignment and measurement timing where applicable. Check for related or overlapping submissions. |
| **Data contents** | Map each output table to its source and give its size, role and row meaning. Explain how multiple tables relate, document source processing and data issues, and link `dataset.py` for the field dictionary. |
| **Sharing and available materials** | Access and reuse terms, attribution, supporting documentation, additional reader dependencies and runnable build/load instructions. |

Cite evidence beside each claim and state when relevant information is unavailable. Use tables for comparable facts and a descriptive subheading with a short paragraph for each open question. **Record each fact once:** maintain field definitions in `dataset.py`; use the proposal for their evidence and interpretation.

### Describe tables and their relationships

Use one row in the proposal's table map per output table. Give the **source location** (file and, where applicable, archive member, sheet or block), **output name**, **row and column counts**, and **role and row meaning**. A role explains what the table contributes, such as observations, descriptions of codes, or a companion sample.

When there are multiple tables, add **Table relationships** below the identifiers:

- **Tables connected by keys.** Name the tables and key columns on both sides. Explain whether one row can match one or several rows on the other side. Report what you checked, including any duplicate lookup keys or unmatched records.
- **Tables aligned by position.** Identify the pairs and the source ordering that aligns them. Explain how you verified the alignment.
- **Tables without a documented link.** Explain how they differ, for example by cohort, sample or time window. State whether overlap is known and whether the release provides a way to match records.

The Diabetes 130-US Hospitals package reads one encounter file and the three blocks of `IDS_mapping.csv` as four output tables. [Original UCI release](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008)

| Output table | What one row represents | How it relates to the other tables |
| --- | --- | --- |
| `encounters` | One inpatient stay | Contains the three codes below. `encounter_id` identifies the stay, and `patient_nbr` groups stays for the same patient. |
| `admission_type_codes` | One category for how the admission was classified, such as Emergency or Elective | Explains `encounters.admission_type_id` through `admission_type_id`. |
| `admission_source_codes` | One admission source, such as physician referral or transfer from another hospital | Explains `encounters.admission_source_id` through `admission_source_id`. |
| `discharge_disposition_codes` | One category for where the patient went or their recorded status at discharge | Explains `encounters.discharge_disposition_id` through `discharge_disposition_id`. |

Each stay matches one row in each lookup table, and many stays can share the same code. All observed encounter codes match in this release.

## 3. Complete `dataset.py`

Start from the [Python template](../../website/data-submissions/real-data/DATASET_TEMPLATE.py) and use the [heart-failure definition](../../website/data-submissions/real-data/submissions/heart-failure-clinical-records-uci-519/dataset.py) as a filled example. Complete these parts:

| Declaration | What to supply |
| --- | --- |
| **`DATASET = DatasetDefinition(...)`** | ID, version (start at `1.0.0`), title, description, source homepage, citation, license and license URL, and download description. Write ID and version as literal strings. |
| **`downloads`** | One `Download` per downloaded file: local filename and direct HTTP(S) URL from the original provider. An archive is one download. |
| **`tables`** | One `TableSpec` per output table: unique name, source filename, archive member if applicable, row meaning and fields. Set `expected_rows` when the count is known. |
| **`fields`** | Every source column in order, with its name, type (`integer`, `number` or `string`) and meaning. Add units, category codes and missing markers where applicable; set `nullable=True` where missing values are allowed. |
| **`read_tables(paths)`** | Return `{table_name: DataFrame}` from the local downloaded files. Use `read_csv_table` for supported CSVs, or implement a reader for other layouts. |
| **`notes`** | Source ambiguities and parsing or structural choices that need explanation; use `()` when none apply. |

**Match files to tables.** `TableSpec.source_file` must match a `Download.name`, and each key returned by `read_tables(paths)` must match a `TableSpec.name`. For example, one `source.zip` download can contain `patients.csv` and `visits.csv`: define two tables with `source_file="source.zip"` and their respective `archive_member` paths. For a direct CSV, leave `archive_member=None`.

**Inspect the source before defining its tables.** Check the files, column names, row counts and missing markers. The build command validates these declarations and records the downloaded files automatically.

**Preserve source meaning:**

- Retain observations, source identifiers, column names and order, including repeated measurements. Keep distinct source tables separate and describe their relationships in the proposal.
- Declare missing markers from the source documentation and explain any transformation in the proposal.
- Declare all downloads in `downloads`; have `read_tables(paths)` read the supplied local paths. List additional reader dependencies in the proposal.

The shared builder writes typed Parquet tables and adds `_record_id`, a record position within each table and package version. It is not a person or entity identifier.

## 4. Build, check and load locally

### Install the shared tool

Use a Python environment that meets the [package requirements](../../website/data-submissions/real-data/pyproject.toml). In the commands below, `python` means that environment's interpreter. Run commands and Python examples from the **repository root**.

```text
python -m pip install -e website/data-submissions/real-data
```

### Check the submission and build the package

Replace `your-dataset-id` with your folder name and `your-version` with `DATASET.version` (initially `1.0.0`). Run each command after the preceding one succeeds:

```text
python website/scripts/check_data_contribution.py --track real-data --check-package --local-file "website/data-submissions/real-data/submissions/your-dataset-id/your-dataset-id.md"

python -m real_data build "website/data-submissions/real-data/submissions/your-dataset-id/dataset.py"

python -m real_data check "website/data-submissions/real-data/data-warehouse/your-dataset-id/your-version"
```

| Command | What it checks |
| --- | --- |
| **Submission check** | Paths, the two-file layout, proposal sections, unfinished prompts, Python syntax and required declarations. It does not execute `dataset.py`. |
| **`build`** | Downloads source files, reads the tables and validates columns, types, codes, missing values and any declared row counts. Records source file details automatically. |
| **`check`** | Verifies the generated package's file integrity and agreement between tables and metadata. |

### Load and compare with the source

Run this in the same Python environment, replacing the dataset ID, version and table name:

```python
from real_data import load_dataset

data = load_dataset("your-dataset-id", version="your-version")
records = data.table("records")
print(data.describe())
print(records.head())
```

Read the generated `report.md`. Confirm that **row counts and source columns are retained**, allowing for the added `_record_id`, and that the first five records match the proposal's preview after declared type and missing-value conversions. Check each table and verify any links described in the proposal. Summarize missingness, repeated rows and unresolved findings.

## 5. Submit one dataset per PR

1. On your contribution branch, commit the dataset's **`<dataset-id>.md` and `dataset.py`** in the same folder.
2. Open a PR against `main` using the [real-data PR template](../../.github/PULL_REQUEST_TEMPLATE/real-data.md). Link both files and report the local check, build and loading results.
3. Confirm that **Files changed contains one dataset's submission**, then address the **Website data contribution precheck** and review comments in the same PR.

CI checks the committed files at the PR's current revision; it does not execute `dataset.py` or download data. Maintainers review the source interpretation and build results.

**Existing submissions:** a PR may update either file, provided the final folder contains both. Use a new package version when the source or definition changes. To migrate a ZIP entry, add `dataset.py`, update the proposal and remove that dataset's old ZIP in the same PR.
