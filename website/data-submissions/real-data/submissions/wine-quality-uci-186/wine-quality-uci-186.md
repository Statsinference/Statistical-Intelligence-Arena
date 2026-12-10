# Wine Quality

## Dataset overview

Portuguese Vinho Verde red and white samples were evaluated by laboratory measurements and sensory assessments. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `winequality-red.csv` in file order, loaded as `red`. Shown columns are `fixed acidity`, `volatile acidity`, `citric acid`, `residual sugar`, `chlorides`.

| fixed acidity | volatile acidity | citric acid | residual sugar | chlorides |
| --- | --- | --- | --- | --- |
| 7.4 | 0.7 | 0 | 1.9 | 0.076 |
| 7.8 | 0.88 | 0 | 2.6 | 0.098 |
| 7.8 | 0.76 | 0.04 | 2.3 | 0.092 |
| 11.2 | 0.28 | 0.56 | 1.9 | 0.075 |
| 7.4 | 0.7 | 0 | 1.9 | 0.076 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Portuguese Vinho Verde red and white samples were evaluated by laboratory measurements and sensory assessments. See [Cortez et al. (2009), Modeling wine preferences by data mining from physicochemical properties](https://doi.org/10.1016/j.dss.2009.05.016). [Publisher record](https://archive.ics.uci.edu/dataset/186/wine+quality). |
| **Source version and coverage** | UCI accession 186 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/186/wine+quality) and [original download](https://archive.ics.uci.edu/static/public/186/wine+quality.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The red and white samples are separate files from the same wine quality study. |
| **People or units observed** | One wine sample with laboratory measurements and a sensory quality score. |
| **Measurements and follow-up** | One row is one released wine sample. The two colour files distinguish related samples without a shared sample key. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `winequality-red.csv` | `red` | 1,599 × 12. One wine sample with laboratory measurements and a sensory quality score. |
| `source.zip` → `winequality-white.csv` | `white` | 4,898 × 12. One wine sample with laboratory measurements and a sensory quality score. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The sensory quality score is ordered. Physicochemical measurements retain their original units.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`red`** has 0 missing cells and 240 repeated full rows after applying the declared types and missing markers.
- **`white`** has 0 missing cells and 937 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Cortez et al. (2009), Modeling wine preferences by data mining from physicochemical properties. UCI dataset DOI 10.24432/C56S3T. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/186/wine+quality), [original study or data citation](https://doi.org/10.1016/j.dss.2009.05.016). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/wine-quality-uci-186/dataset.py")
data = load_dataset("wine-quality-uci-186", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
