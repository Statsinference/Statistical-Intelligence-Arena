# Hepatitis

## Dataset overview

The clinical release supplied through G. Gong at Carnegie Mellon contains hepatitis patient characteristics and vital status. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `hepatitis.data` in file order, loaded as `records`. Shown columns are `Class`, `Age`, `Sex`, `Steroid`, `Antivirals`.

| Class | Age | Sex | Steroid | Antivirals |
| --- | --- | --- | --- | --- |
| 2 | 30 | 2 | 1 | 2 |
| 2 | 50 | 1 | 1 | 2 |
| 2 | 78 | 1 | 2 | 2 |
| 2 | 31 | 1 | ? | 1 |
| 2 | 34 | 1 | 2 | 2 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The clinical release supplied through G. Gong at Carnegie Mellon contains hepatitis patient characteristics and vital status. [Publisher record](https://archive.ics.uci.edu/dataset/46/hepatitis). |
| **Source version and coverage** | UCI accession 46 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/46/hepatitis) and [original download](https://archive.ics.uci.edu/static/public/46/hepatitis.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One patient record with hepatitis survival status. |
| **Measurements and follow-up** | Each row records a patient case. The source does not give an individual follow-up time or assignment mechanism for treatment. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `hepatitis.data` | `records` | 155 × 20. One patient record with hepatitis survival status. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** Gail Gong supplied the clinical data via Bojan Cestnik. The archive gives no original collection site or time to vital status assessment. `Class` uses `1` for died and `2` for lived. Bilirubin is continuous. The numbers listed for it in the codebook are candidate discretization boundaries. [Source codebook](https://archive.ics.uci.edu/ml/machine-learning-databases/hepatitis/hepatitis.names).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Clinical indicators.** Antiviral use, fatigue, malaise, anorexia, a firm liver, palpable spleen, spider veins, ascites, and varices are coded `1` Yes and `2` No. `Histology` is whether histology was performed and uses `1` No and `2` Yes. The UCI codebook names categories without explicit numeric assignments. The numeric directions here follow the archived mldata conversion and published category totals. Those sources disagree on the code direction for sex, steroid use, and liver enlargement, so their original integers are shown without a definitive mapping. [Turney, Table 19](https://doi.org/10.1613/jair.120), [mldata relabeling notes](https://mldata-static.ml.tu-berlin.de/repository/data/viewslug/uci-20070111-hepatitis/index.html), [Koutsojannis et al., Table 1a](https://doi.org/10.1007/978-3-540-88069-1_13).

**Checks and findings.** **`records`** has 167 missing cells (including `Protime` 67, `Alk Phosphate` 29, `Albumin` 16) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Credit Gail Gong and Bojan Cestnik for providing the data to UCI. UCI dataset DOI 10.24432/C5Q59J. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/46/hepatitis). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/hepatitis-survival-uci-46/dataset.py")
data = load_dataset("hepatitis-survival-uci-46", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
