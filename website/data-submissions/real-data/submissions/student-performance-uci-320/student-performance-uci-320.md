# Student Performance

## Dataset overview

The data combine reports and questionnaires from two Portuguese secondary schools in Mathematics and Portuguese. The records support comparisons of grades and attendance across subjects and schools. This contribution packages the released tables.

### Data preview (first five rows)

First five source records from `student.zip → student-mat.csv` in file order, loaded as `mathematics`. Shown columns are `school`, `sex`, `age`, `address`, `famsize`.

| school | sex | age | address | famsize |
| --- | --- | --- | --- | --- |
| GP | F | 18 | U | GT3 |
| GP | F | 17 | U | GT3 |
| GP | F | 15 | U | LE3 |
| GP | F | 15 | U | GT3 |
| GP | F | 16 | U | GT3 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The study combined school reports and questionnaires from two public schools in Portugal’s Alentejo region during 2005–2006. [Original study](https://qn1-next.xuetangonline.com/17744286543388.pdf) and [publisher record](https://archive.ics.uci.edu/dataset/320/student+performance). |
| **Source version and coverage** | UCI accession 320 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/320/student+performance) and [original download](https://archive.ics.uci.edu/static/public/320/student+performance.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The mathematics and Portuguese files cover two subjects at the same two schools and may include the same students. The source provides a cross-subject matching script. |
| **People or units observed** | One student’s record for this school subject. |
| **Measurements and follow-up** | Each file describes one subject. `G1`, `G2` and `G3` are the first-period, second-period and final third-period grades, respectively. The released tables have no common student ID. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `student.zip` → `student-mat.csv` | `mathematics` | 395 × 33. One student’s record for this school subject. |
| `source.zip` → `student.zip` → `student-por.csv` | `portuguese` | 649 × 33. One student’s record for this school subject. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Matching records across subjects

The source script `student-merge.R` joins on `school`, `sex`, `age`, `address`, `famsize`, `Pstatus`, `Medu`, `Fedu`, `Mjob`, `Fjob`, `reason`, `nursery` and `internet`. Reproducing that join yields 382 row pairs across 366 distinct combinations. Some combinations match more than one record in the same subject, so the number of students represented by these matches is unverified.

### Preparation and data notes

**Upstream preparation.** The source combines school reports with questionnaire responses. Its `failures` coding description differs from observed codes `0` through `3`. The reader preserves the published values.

**This contribution.** Loads the two CSV files in `student.zip` in their original order. `.student.zip_old` is outside the declared table scope.

**Checks and findings.**

- **`mathematics`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`portuguese`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Cortez and Silva (2008), Using Data Mining to Predict Secondary School Student Performance. UCI dataset DOI 10.24432/C5TG7T. |
| **Documentation** | The source archive includes `student.txt` and `student-merge.R`. [UCI file list and documentation](https://archive.ics.uci.edu/dataset/320/student+performance). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/student-performance-uci-320/dataset.py")
data = load_dataset("student-performance-uci-320", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
