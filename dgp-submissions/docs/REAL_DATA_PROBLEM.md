# Contribute a real dataset

**Submit one dataset per pull request: one proposal (`.md`) and one ZIP archive of the original data (`.zip`).**

[Proposal template](../../website/data-submissions/real-data/TEMPLATE.md) · [PBC example](../../website/data-submissions/real-data/EXAMPLE.md) · [Heart-failure example](../../website/data-submissions/real-data/submissions/heart-failure-clinical-records-uci-519/heart-failure-clinical-records-uci-519.md)

## 1. Submit the proposal and data together

Create one folder per dataset under **`website/data-submissions/real-data/submissions/`**. Use the same dataset ID for the folder, proposal and ZIP:

```text
website/data-submissions/real-data/submissions/
└── <dataset-id>/
    ├── <dataset-id>.md
    └── <dataset-id>.zip
```

- **Name:** replace `<dataset-id>` with a stable name using lowercase letters, digits and hyphens.
- **ZIP contents:** include the provider's original data files and accompanying codebooks or license notices. Preserve filenames, useful subfolders and file contents. Use ZIP compression; keep values, column names, row order and missing-value codes unchanged.
- **Download link:** link the ZIP from the proposal as `[Download original data](<dataset-id>.zip)` and list its data files by their paths inside the archive.

**Before submitting:** confirm that the sharing terms permit repository inclusion. If redistribution is restricted or the ZIP exceeds GitHub's [100 MiB file limit](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github), contact the maintainers to arrange delivery.

## 2. Write the proposal

Copy the [proposal template](../../website/data-submissions/real-data/TEMPLATE.md) and **keep its four level-two headings exactly as written**. Replace every `[TODO: ...]` prompt. Use the tables for comparable facts, cite sources beside the claims they support and record each fact once.

### Dataset overview

| Required item | What to include |
| --- | --- |
| **Summary** | A short paragraph describing what the data record, their value for statistical research and your connection to the contribution. |
| **Five-row preview** | The first five records of an included data table, in file order. Keep original names and values. For a wide table, show selected columns and name that selection. |

### Origin and collection

| Required item | What to include |
| --- | --- |
| **Original collection** | Study or collecting team, setting and collection period, with supporting sources. |
| **Supplied version and coverage** | Provider reference, release or download date and original download link. State which tables, samples and measurement periods are included; note relevant release materials left out of the submission and why. |
| **Related data** | Check existing entries for the same study or overlapping samples. Link any matches and describe whether they are another copy, version, subset or supplement. Note uncertain relationships directly. |
| **Observed units and design** | Who or what was observed; recruitment or sampling, groups, weights and treatment assignment where applicable. Identify the files, columns and values that distinguish these groups or records. |
| **Measurement timing** | Connect measurement times, repeated observations, follow-up and censoring to the relevant columns or documented collection schedule. State unavailable details directly. |

### Data contents

| Required item | What to include |
| --- | --- |
| **Files** | Relative ZIP download link and file size. List each data member's path, format, row/column counts and row meaning. |
| **Identifiers and table links** | Record identifiers and uniqueness; for multiple tables, give the join keys and one-to-one or one-to-many relationships. State when identifiers are absent. |
| **Field dictionary** | Original field names, meanings, units and value codes. Explain shared missing-value conventions once. For many fields, summarize groups and link the complete codebook. |
| **Preparation and checks** | Upstream processing, packaging for this contribution, and findings from reading the files: missing values, identifiers and notable data issues. |
| **Open questions** | A descriptive subheading and short paragraph for each unresolved issue: what is known, what needs clarification and why it matters. Use “None identified” when appropriate. |

### Sharing and available materials

| Required item | What to include |
| --- | --- |
| **Use and redistribution** | License or permission for the included copy, required attribution and sharing conditions. |
| **Documentation** | Codebooks, collection notes, publications or code. Reuse earlier references when sufficient. |
| **Reading instructions** | For tabular data, include minimal runnable code in the proposal to read the ZIP and parse its tables. State dependencies, working directory, member paths, encoding, delimiter or worksheet, and missing-value handling. |

## 3. Check and submit

### Step 1 — Prepare the dataset folder

Create `website/data-submissions/real-data/submissions/<dataset-id>/`. Copy the [proposal template](../../website/data-submissions/real-data/TEMPLATE.md) into it as `<dataset-id>.md`, complete Section 2's requirements, and place `<dataset-id>.zip` beside it.

### Step 2 — Check the proposal and ZIP

From the repository root, run the following command, replacing `<dataset-id>` with your folder name:

```bash
python3 website/scripts/check_data_contribution.py \
  --track real-data \
  --local-file website/data-submissions/real-data/submissions/<dataset-id>/<dataset-id>.md \
  --check-package
```

This checks **the required proposal sections, unfinished template prompts, matching folder/file names and ZIP structure and size**. Fix any errors. Check the ZIP's size in your file manager, run the proposal's reading instructions and confirm that the preview matches the data.

### Step 3 — Submit one dataset per PR

Commit the dataset folder on your contribution branch and open a PR against the repository's `main`. **Use the [real-data PR description template](../../.github/PULL_REQUEST_TEMPLATE/real-data.md)**, link the proposal and ZIP, and complete its checklist.

In **Files changed**, confirm that the PR contains **one dataset folder with its proposal and original-data ZIP**. Check **Website data contribution precheck** and address review comments in the same PR.

**Updates:** documentation corrections may change only the existing proposal. If the data change, update the ZIP, source version and affected descriptions together.
