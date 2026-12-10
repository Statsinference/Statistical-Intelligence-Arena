# Maternal Health Risk

## Dataset overview

The provider reports maternal monitoring measurements from rural hospitals, community clinics and maternal care centers in Bangladesh. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `Maternal Health Risk Data Set.csv` in file order, loaded as `records`. Shown columns are `Age`, `SystolicBP`, `DiastolicBP`, `BS`, `BodyTemp`.

| Age | SystolicBP | DiastolicBP | BS | BodyTemp |
| --- | --- | --- | --- | --- |
| 25 | 130 | 80 | 15 | 98 |
| 35 | 140 | 90 | 13 | 98 |
| 29 | 90 | 70 | 8 | 100 |
| 30 | 140 | 85 | 7 | 98 |
| 35 | 120 | 60 | 6.1 | 98 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The provider reports maternal monitoring measurements from rural hospitals, community clinics and maternal care centers in Bangladesh. [Publisher record](https://archive.ics.uci.edu/dataset/863/maternal+health+risk). |
| **Source version and coverage** | UCI accession 863. The [release page](https://archive.ics.uci.edu/dataset/863/maternal+health+risk) lists 1,013 instances, while the [deposited CSV archive](https://archive.ics.uci.edu/static/public/863/maternal+health+risk.zip) contains 1,014 data rows. The package includes all 1,014. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One released maternal monitoring record with vital signs and assigned risk. |
| **Measurements and follow-up** | The file records measurements and a source-assigned risk category. It includes neither patient IDs nor dates. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `Maternal Health Risk Data Set.csv` | `records` | 1,014 × 7. One released maternal monitoring record with vital signs and assigned risk. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** UCI describes `RiskLevel` as predicted risk intensity based on the recorded measurements. The release does not specify the assignment rule or document subsequent maternal outcomes.

**This contribution.** Reads the deposited CSV in file order and retains every row. There are 562 full repeats beyond their first occurrence. Among 416 distinct six-measurement profiles, 35 have more than one risk label and account for 215 rows. The file has no patient identifier or date for distinguishing repeated visits from different patients.

**Checks and findings.** **`records`** has 0 missing cells and 562 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Ahmed et al., Review and Analysis of Risk Factor of Maternal Health in Remote Area Using the Internet of Things. UCI dataset DOI 10.24432/C5DP5D. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/863/maternal+health+risk). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/maternal-health-risk-uci-863/dataset.py")
data = load_dataset("maternal-health-risk-uci-863", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
