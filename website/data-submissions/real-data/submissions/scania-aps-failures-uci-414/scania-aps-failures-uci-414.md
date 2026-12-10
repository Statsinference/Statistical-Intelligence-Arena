# IDA2016Challenge

## Dataset overview

Scania recorded failures and anonymized operating summaries from heavy trucks in normal service and released expert-selected cases for IDA 2016. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `to_uci/aps_failure_training_set.csv` in file order, loaded as `source_training`. Shown columns are `class`, `aa_000`, `ab_000`, `ac_000`, `ad_000`.

| class | aa_000 | ab_000 | ac_000 | ad_000 |
| --- | --- | --- | --- | --- |
| neg | 76698 | na | 2130706438 | 280 |
| neg | 33058 | na | 0 | na |
| neg | 41040 | na | 228 | 100 |
| neg | 12 | 0 | 70 | 66 |
| neg | 60874 | na | 1368 | 458 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Scania recorded failures and anonymized operating summaries from heavy trucks in normal service and released expert-selected cases for IDA 2016. [Publisher record](https://archive.ics.uci.edu/dataset/414/ida2016challenge). |
| **Source version and coverage** | UCI accession 414 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/414/ida2016challenge) and [original download](https://archive.ics.uci.edu/static/public/414/ida2016challenge.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One selected failure case from a heavy truck in service. |
| **Measurements and follow-up** | One case is a fault record. The positive class denotes an air-pressure-system component fault. The other class denotes another component fault. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `to_uci/aps_failure_training_set.csv` | `source_training` | 60,000 × 171. One selected failure case from a heavy truck in service. |
| `source.zip` → `to_uci/aps_failure_test_set.csv` | `source_test` | 16,000 × 171. One selected failure case from a heavy truck in service. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The archive anonymizes counter names and histogram bin boundaries. Its source training and test sets are maintained as two tables.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`source_training`** has 850,015 missing cells (including `br_000` 49,264, `bq_000` 48,722, `bp_000` 47,740) and 0 repeated full rows after applying the declared types and missing markers.
- **`source_test`** has 228,680 missing cells (including `br_000` 13,129, `bq_000` 12,981, `bp_000` 12,721) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [GPL-3.0-or-later](https://www.gnu.org/licenses/gpl-3.0.html) per the provider. Cite Scania CV AB (2016), APS Failure and Operational Data for Scania Trucks. UCI dataset DOI 10.24432/C5V60Q. The UCI page lists CC BY 4.0, while the files carry Scania’s GPL notice. The definition records the notice accompanying the data, including the later-version option. _The source notice identifies Scania CV AB as copyright holder and requires retention of the GPL notice when sharing the data._ |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/414/ida2016challenge), Scania’s license notice in the downloaded files and in to_uci/aps_failure_description.txt. |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/scania-aps-failures-uci-414/dataset.py")
data = load_dataset("scania-aps-failures-uci-414", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
