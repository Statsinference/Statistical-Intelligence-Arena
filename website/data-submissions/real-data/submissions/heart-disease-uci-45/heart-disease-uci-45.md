# Heart Disease

## Dataset overview

The repository brings together the Cleveland, Hungary, Switzerland and Long Beach VA heart disease databases. The four cohorts support comparisons of clinical measurements and diagnostic coding across sites. This contribution packages the released tables.

### Data preview (first five rows)

First five source records from `processed.cleveland.data` in file order, loaded as `cleveland`. Shown columns are `age`, `sex`, `cp`, `trestbps`, `chol`.

| age | sex | cp | trestbps | chol |
| --- | --- | --- | --- | --- |
| 63.0 | 1.0 | 1.0 | 145.0 | 233.0 |
| 67.0 | 1.0 | 4.0 | 160.0 | 286.0 |
| 67.0 | 1.0 | 4.0 | 120.0 | 229.0 |
| 37.0 | 1.0 | 3.0 | 130.0 | 250.0 |
| 41.0 | 0.0 | 2.0 | 130.0 | 204.0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The repository brings together the Cleveland, Hungary, Switzerland and Long Beach VA heart disease databases. [Publisher record](https://archive.ics.uci.edu/dataset/45/heart+disease). |
| **Source version and coverage** | UCI accession 45 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/45/heart+disease) and [original download](https://archive.ics.uci.edu/static/public/45/heart+disease.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The four processed cohort files come from the four sites in the same UCI release. [Heart Failure Clinical Records](../heart-failure-clinical-records-uci-519/heart-failure-clinical-records-uci-519.md) is a separate cohort. |
| **People or units observed** | One patient in the provider’s processed 14-field cohort. |
| **Measurements and follow-up** | One patient record per row of a site file. The processed tables lack a cross-site patient key. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `processed.cleveland.data` | `cleveland` | 303 × 14. One patient in the provider’s processed 14-field cohort. |
| `source.zip` → `processed.hungarian.data` | `hungary` | 294 × 14. One patient in the provider’s processed 14-field cohort. |
| `source.zip` → `processed.switzerland.data` | `switzerland` | 123 × 14. One patient in the provider’s processed 14-field cohort. |
| `source.zip` → `processed.va.data` | `va_long_beach` | 200 × 14. One patient in the provider’s processed 14-field cohort. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The package contains the processed 14-field files for Cleveland, Hungary, Switzerland, and VA Long Beach, derived from the larger 76-attribute records. The codebook defines `thal` as `3` normal, `6` fixed defect, and `7` reversible defect. UCI describes `num` as angiographic heart-disease status and distinguishes absence (`0`) from presence (`1`–`4`). Separate clinical definitions for the four positive grades are unspecified. [Source codebook](https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/heart-disease.names).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Site-specific cholesterol values.** All 123 Switzerland records and 49 of 200 VA Long Beach records have the source value `0` in `chol`, in addition to seven explicit `?` values at VA Long Beach. The codebook gives mg/dL for serum cholesterol and does not establish what those site zeros represent. The package preserves the zeros and the distinct question-mark missing values.

**Checks and findings.**

- **`cleveland`** has 6 missing cells (including `ca` 4, `thal` 2) and 0 repeated full rows after applying the declared types and missing markers.
- **`hungary`** has 782 missing cells (including `ca` 291, `thal` 266, `slope` 190) and 1 repeated full row after applying the declared types and missing markers.
- **`switzerland`** has 273 missing cells (including `ca` 118, `fbs` 75, `thal` 52) and 0 repeated full rows after applying the declared types and missing markers.
- **`va_long_beach`** has 698 missing cells (including `ca` 198, `thal` 166, `slope` 102) and 1 repeated full row after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Janosi, Steinbrunn, Pfisterer and Detrano, Heart Disease. UCI dataset DOI 10.24432/C52P4X. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/45/heart+disease). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/heart-disease-uci-45/dataset.py")
data = load_dataset("heart-disease-uci-45", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
