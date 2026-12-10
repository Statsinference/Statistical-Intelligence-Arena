# Productivity Prediction of Garment Employees

## Dataset overview

Factory staff recorded and verified team-level apparel production observations. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `garments_worker_productivity.csv` in file order, loaded as `team_records`. Shown columns are `date`, `quarter`, `department`, `day`, `team`.

| date | quarter | department | day | team |
| --- | --- | --- | --- | --- |
| 1/1/2015 | Quarter1 | sweing | Thursday | 8 |
| 1/1/2015 | Quarter1 | finishing  | Thursday | 1 |
| 1/1/2015 | Quarter1 | sweing | Thursday | 11 |
| 1/1/2015 | Quarter1 | sweing | Thursday | 12 |
| 1/1/2015 | Quarter1 | sweing | Thursday | 6 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Factory staff entered production records manually and industry experts verified them. [UCI dataset description](https://archive.ics.uci.edu/dataset/597/productivity+prediction+of+garment+employees) and [Imran, Rahim and Ahmed (2021)](https://www.inderscience.com/info/inarticle.php?artid=118183). |
| **Source version and coverage** | UCI accession 597 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/597/productivity+prediction+of+garment+employees) and [original download](https://archive.ics.uci.edu/static/public/597/productivity+prediction+of+garment+employees.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One reported production record for a garment factory team. |
| **Measurements and follow-up** | One report describes a team within a department on a date. Team numbers recur across departments and dates. The release has no worker identifier. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `garments_worker_productivity.csv` | `team_records` | 1,197 × 15. One reported production record for a garment factory team. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The source specifies month/day/year dates. Every date agrees with the weekday column, from January 1 through March 11, 2015. The `quarter` column uses five labels, including 44 `Quarter5` rows, although UCI describes four segments. The 506 missing `wip` entries are all in finishing records.

**This contribution.** Keeps the date strings, department spellings (including trailing spaces), fractional staff counts and the 37 productivity values above 1. The publisher does not specify the unit for `idle_time`.

**Checks and findings.** **`team_records`** has 506 missing cells (including `wip` 506) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Productivity Prediction of Garment Employees dataset. UCI dataset DOI 10.24432/C51S6D. |
| **Documentation** | [UCI collection and variable notes](https://archive.ics.uci.edu/dataset/597/productivity+prediction+of+garment+employees). The publisher specifies minutes for SMV and overtime and Bangladeshi taka (BDT) for incentives. |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/garment-worker-productivity-uci-597/dataset.py")
data = load_dataset("garment-worker-productivity-uci-597", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
