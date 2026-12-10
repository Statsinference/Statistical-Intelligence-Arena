# Predict Students' Dropout and Academic Success

## Dataset overview

The data integrate records from a Portuguese higher-education institution across several undergraduate programs. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `data.csv` in file order, loaded as `students`. Shown columns are `Marital status`, `Application mode`, `Application order`, `Course`, `Daytime/evening attendance `.

| Marital status | Application mode | Application order | Course | Daytime/evening attendance  |
| --- | --- | --- | --- | --- |
| 1 | 17 | 5 | 171 | 1 |
| 1 | 15 | 1 | 9254 | 1 |
| 1 | 1 | 5 | 9070 | 1 |
| 1 | 17 | 2 | 9773 | 1 |
| 2 | 39 | 1 | 8014 | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The data integrate records from a Portuguese higher-education institution across several undergraduate programs. See [Realinho et al. (2022), Predicting Student Dropout and Academic Success](https://doi.org/10.3390/data7110146). [Publisher record](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success). |
| **Source version and coverage** | UCI accession 697 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success) and [original download](https://archive.ics.uci.edu/static/public/697/predict+students+dropout+and+academic+success.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One student record from a Portuguese higher-education institution. |
| **Measurements and follow-up** | Enrollment records precede the first- and second-semester academic summaries. The publisher assesses `Target` at the end of the normal program duration (typically three years, four for Nursing). The file supplies no student identifier. [Realinho et al. (2022), Table 1 and §2](https://doi.org/10.3390/data7110146). |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `data.csv` | `students` | 4,424 × 37. One student record from a Portuguese higher-education institution. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The authors integrated institutional records with macroeconomic series and report handling anomalies, unexplained outliers and missing values before release. Their data paper gives the grouping by collection stage. UCI does not give the unit or reference period of the `GDP` series.

**This contribution.** Loads the released `data.csv` with the original headings, including `Nacionality` and the trailing tab in the attendance heading.

**Checks and findings.** **`students`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Realinho et al. (2022), Predicting Student Dropout and Academic Success. UCI also requests citation of [Martins et al. (2021)](https://doi.org/10.1007/978-3-030-72657-7_16). UCI dataset DOI 10.24432/C5MC89. |
| **Documentation** | The UCI variables table contains detailed occupation codes. The paper’s Table 1 assigns the second-semester field for units without evaluations to the second semester. [UCI variables table](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success) and [original paper](https://doi.org/10.3390/data7110146). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/student-dropout-academic-success-uci-697/dataset.py")
data = load_dataset("student-dropout-academic-success-uci-697", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
