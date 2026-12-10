# Primary Tumor

## Dataset overview

The Ljubljana oncology institute contributed clinical cases recording primary tumor diagnoses and metastasis locations. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `primary-tumor.data` in file order, loaded as `records`. Shown columns are `class`, `age`, `sex`, `histologic-type`, `degree-of-diffe`.

| class | age | sex | histologic-type | degree-of-diffe |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | ? | 3 |
| 1 | 1 | 1 | ? | 3 |
| 1 | 1 | 2 | 2 | 3 |
| 1 | 1 | 2 | ? | 3 |
| 1 | 1 | 2 | ? | 3 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The Ljubljana oncology institute contributed clinical cases recording primary tumor diagnoses and metastasis locations. [Publisher record](https://archive.ics.uci.edu/dataset/83/primary+tumor). |
| **Source version and coverage** | UCI accession 83 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/83/primary+tumor) and [original download](https://archive.ics.uci.edu/static/public/83/primary+tumor.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The Ljubljana Institute of Oncology also provided [Breast Cancer (UCI 14)](https://archive.ics.uci.edu/dataset/14/breast+cancer). Neither release supplies a shared patient key, so patient overlap is unknown. |
| **People or units observed** | One oncology case with a primary tumor class and metastasis indicators. |
| **Measurements and follow-up** | Observation dates and case identifiers are absent. Each row is one clinical case with coded demographics, histology and involved sites. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `primary-tumor.data` | `records` | 339 × 18. One oncology case with a primary tumor class and metastasis indicators. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** Each integer category is the one-based position of its label in the codebook. Metastasis indicators use `1` for yes, `2` for no, and `?` where the source marks the value unknown. [Source codebook](https://archive.ics.uci.edu/ml/machine-learning-databases/primary-tumor/primary-tumor.names).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Primary-site codes.** `1` lung, `2` head and neck, `3` esophagus, `4` thyroid, `5` stomach, `6` duodenum and small intestine, `7` colon, `8` rectum, `9` anus, `10` salivary glands, `11` pancreas, `12` gallbladder, `13` liver, `14` kidney, `15` bladder, `16` testis, `17` prostate, `18` ovary, `19` uterine corpus, `20` uterine cervix, `21` vagina, `22` breast. Code `9` is defined in the codebook and has zero rows in the release.

**Checks and findings.** **`records`** has 225 missing cells (including `degree-of-diffe` 155, `histologic-type` 67, `skin` 1) and 30 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Credit the University Medical Centre, Institute of Oncology, Ljubljana, and thank M. Zwitter and M. Soklic for providing the data, as requested by the codebook. UCI dataset DOI 10.24432/C5WK5Q. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/83/primary+tumor). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/ljubljana-primary-tumor-uci-83/dataset.py")
data = load_dataset("ljubljana-primary-tumor-uci-83", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
