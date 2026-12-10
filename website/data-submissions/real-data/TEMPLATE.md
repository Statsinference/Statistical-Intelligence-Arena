# [TODO: Dataset name]

## Dataset overview

[TODO: Describe what the data record, their value for statistical research and your connection to the contribution.]

### Data preview (first five rows)

[TODO: Choose one main table. Name its source file (including the archive member, if applicable) and output table, and show its first five rows in source order. Keep original names and values; identify any selected columns.]

| [TODO: Column 1] | [TODO: Column 2] | [TODO: Column 3] |
| --- | --- | --- |
| [TODO: Row 1 value] | [TODO: Value] | [TODO: Value] |
| [TODO: Row 2 value] | [TODO: Value] | [TODO: Value] |
| [TODO: Row 3 value] | [TODO: Value] | [TODO: Value] |
| [TODO: Row 4 value] | [TODO: Value] | [TODO: Value] |
| [TODO: Row 5 value] | [TODO: Value] | [TODO: Value] |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | [TODO: Study/team, setting and collection period, with supporting sources.] |
| **Source version and coverage** | [TODO: Provider, original download link and provider's release/version or stable release reference, with a release date if available. State when no version is supplied. Describe included tables, samples, periods and relevant omissions.] |
| **Related data** | [TODO: Link existing same-study or overlapping entries and explain their relationships. State when none are found or a relationship is uncertain.] |
| **People or units observed** | [TODO: Recruitment/sampling, groups, weights and assignment/exposure where relevant; identify the corresponding source columns and values.] |
| **Measurements and follow-up** | [TODO: Known measurement times, follow-up, repeated observations and censoring, tied to source columns or documentation. State when relevant details are unavailable.] |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Source file, sheet or block | Output table | Rows × source columns | Role and row meaning |
| --- | --- | --- | --- |
| [TODO: Name the source file and any archive member, sheet or block.] | [TODO: TableSpec.name. Add one row per output table.] | [TODO: Source row and column counts.] | [TODO: Say what this table contributes and what one row represents.] |

**Record identifiers.** [TODO: Name the identifiers, say what each identifies and whether it is unique within its table. State when relevant identifiers are unavailable.]

**Table relationships.** [TODO: Name the output tables on both sides of each relationship. Keep the prompts that apply, or omit this block for a single-table dataset.]

- **Join by key.** [TODO: List the key columns on both sides. Say whether each row can match one or multiple rows in the other table and report any duplicate lookup keys or unmatched rows you found.]
- **Alignment by position.** [TODO: Describe how the original row order links the tables and how you checked it.]
- **No documented link.** [TODO: Describe the differences in cohort, sample or time window and any known overlap.]

**Field interpretation.** [TODO: Link the source codebook and explain field-specific conventions. Refer to dataset.py for the complete dictionary and reuse earlier timing explanations. Put unresolved interpretation questions under Open questions.]

### Preparation and data notes

| Item | Details |
| --- | --- |
| **Upstream preparation** | [TODO: Known filtering, imputation, recoding or derived variables, with evidence.] |
| **This contribution** | [TODO: Explain how read_tables reads the source files and any parsing/structural transformations.] |
| **Checks and findings** | [TODO: Summarize important data findings, such as missingness or repeated rows. Record linking results under Table relationships. Identify any partial inspection. Report validation commands and pass/fail results in the PR description.] |

### Open questions

#### [TODO: A descriptive question, such as “When were the measurements taken?”]

[TODO: Briefly describe the uncertainty, available evidence and its impact on interpreting the data. Include a way to clarify it if known. Add a subheading for each further question. If none remain, delete the example question heading and replace this prompt with “None identified.”]

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [TODO: Source access conditions, license, required attribution and conditions for use or redistribution of derived packages.] |
| **Documentation** | [TODO: Codebooks, collection notes, publications or code. Reuse earlier references where sufficient.] |
| **Reader dependencies** | [TODO: List packages needed beyond the shared real_data installation, with version constraints only where compatibility requires them. If none are needed, write “Shared real_data dependencies only.”] |

### How to build and load

[TODO: Set the dataset ID, package version and table name below to match DATASET.dataset_id, DATASET.version and TableSpec.name in dataset.py. Use the table shown in the preview; for multiple tables, verify that each loads.]

Run from the repository root after installing the shared tool as described in the [collection guide](https://github.com/Statsinference/Statistical-Intelligence-Arena/blob/main/dgp-submissions/docs/REAL_DATA_PROBLEM.md).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/your-dataset-id/dataset.py")
data = load_dataset("your-dataset-id", version="your-version")
records = data.table("your-table-name")
print(records.head())
```
