# Breast Cancer

## Dataset overview

The University Medical Centre, Institute of Oncology in Ljubljana supplied patient records with breast cancer recurrence status. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `breast-cancer.data` in file order, loaded as `records`. Shown columns are `Class`, `age`, `menopause`, `tumor-size`, `inv-nodes`.

| Class | age | menopause | tumor-size | inv-nodes |
| --- | --- | --- | --- | --- |
| no-recurrence-events | 30-39 | premeno | 30-34 | 0-2 |
| no-recurrence-events | 40-49 | premeno | 20-24 | 0-2 |
| no-recurrence-events | 40-49 | premeno | 20-24 | 0-2 |
| no-recurrence-events | 60-69 | ge40 | 15-19 | 0-2 |
| no-recurrence-events | 40-49 | premeno | 0-4 | 0-2 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The University Medical Centre, Institute of Oncology in Ljubljana supplied patient records with breast cancer recurrence status. [Publisher record](https://archive.ics.uci.edu/dataset/14/breast+cancer). |
| **Source version and coverage** | UCI accession 14 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/14/breast+cancer) and [original download](https://archive.ics.uci.edu/static/public/14/breast+cancer.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The Ljubljana Institute of Oncology also provided [Primary Tumor (UCI 83)](https://archive.ics.uci.edu/dataset/83/primary+tumor). Neither release supplies a shared patient key, so patient overlap is unknown. |
| **People or units observed** | One patient case from the Ljubljana oncology data. |
| **Measurements and follow-up** | The release reports age, tumor size and involved nodes in intervals. Patient keys and follow-up times are absent. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `breast-cancer.data` | `records` | 286 × 10. One patient case from the Ljubljana oncology data. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The recurrence classes describe the recorded presence or absence of a recurrence event. The codebook gives no common follow-up window. [Source codebook](https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer/breast-cancer.names).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Field meanings.** `age` uses age bands in years. `tumor-size` and `inv-nodes` are source intervals for tumor size and the number of involved nodes. `deg-malig` uses the three recorded malignancy grades, `1`, `2`, and `3`. The archive and publisher variable table leave the tumor-size unit and the malignancy grading criteria unspecified.

**Checks and findings.** **`records`** has 9 missing cells (including `node-caps` 8, `breast-quad` 1) and 14 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Credit the University Medical Centre, Institute of Oncology, Ljubljana, and thank M. Zwitter and M. Soklic for providing the data, as requested by the codebook. UCI dataset DOI 10.24432/C51P4M. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/14/breast+cancer). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/breast-cancer-uci-14/dataset.py")
data = load_dataset("breast-cancer-uci-14", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
