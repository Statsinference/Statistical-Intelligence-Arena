# Blood Transfusion Service Center

## Dataset overview

The Blood Transfusion Service Center in Hsin-Chu City, Taiwan, released a sample of donor histories. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `transfusion.data` in file order, loaded as `records`. Shown columns are `Recency (months)`, `Frequency (times)`, `Monetary (c.c. blood)`, `Time (months)`, `whether he/she donated blood in March 2007`.

| Recency (months) | Frequency (times) | Monetary (c.c. blood) | Time (months) | whether he/she donated blood in March 2007 |
| --- | --- | --- | --- | --- |
| 2  | 50 | 12500 | 98  | 1 |
| 0  | 13 | 3250 | 28  | 1 |
| 1  | 16 | 4000 | 35  | 1 |
| 2  | 20 | 5000 | 45  | 1 |
| 1  | 24 | 6000 | 77  | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The Blood Transfusion Service Center in Hsin-Chu City, Taiwan, collected donations with a mobile unit that visited a local university about every three months. The study randomly sampled 748 donors from the center’s database. [Source archive and codebook](https://archive.ics.uci.edu/static/public/176/blood+transfusion+service+center.zip). |
| **Source version and coverage** | UCI accession 176 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/176/blood+transfusion+service+center) and [original download](https://archive.ics.uci.edu/static/public/176/blood+transfusion+service+center.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One blood donor, with donation history and March 2007 donation status. |
| **Measurements and follow-up** | Recency measures months since the last donation and Time measures months since the first. The release does not give the date used to calculate those intervals. The separate indicator records whether a donor gave blood in March 2007. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `transfusion.data` | `records` | 748 × 5. One blood donor, with donation history and March 2007 donation status. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The release reports donation counts and cumulative volume in cubic centimeters.

**This contribution.** Reads the original headers and record order in `transfusion.data`.

**Checks and findings.** All 748 rows satisfy `Monetary = 250 × Frequency`. The table has no missing cells and contains 215 repeated full rows.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per UCI. The source codebook requests retention of the copyright notice for Prof. I-Cheng Yeh and citation of the study. UCI dataset DOI 10.24432/C5GS39. [Yeh, Yang and Ting (2009)](https://doi.org/10.1016/j.eswa.2008.07.018). |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/176/blood+transfusion+service+center), [original study or data citation](https://doi.org/10.1016/j.eswa.2008.07.018). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/blood-transfusion-uci-176/dataset.py")
data = load_dataset("blood-transfusion-uci-176", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
