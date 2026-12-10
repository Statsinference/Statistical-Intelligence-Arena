# Superconductivty Data

## Dataset overview

The authors compiled material compositions and measured critical temperatures from SuperCon and derived elemental properties. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `train.csv` in file order, loaded as `descriptors`. Shown columns are `number_of_elements`, `mean_atomic_mass`, `wtd_mean_atomic_mass`, `gmean_atomic_mass`, `wtd_gmean_atomic_mass`.

| number_of_elements | mean_atomic_mass | wtd_mean_atomic_mass | gmean_atomic_mass | wtd_gmean_atomic_mass |
| --- | --- | --- | --- | --- |
| 4 | 88.9444675 | 57.8626922857143 | 66.3615924315719 | 36.1166119053847 |
| 5 | 92.729214 | 58.5184161428571 | 73.1327872225065 | 36.3966020291995 |
| 4 | 88.9444675 | 57.8852418571429 | 66.3615924315719 | 36.1225090359592 |
| 4 | 88.9444675 | 57.8739670714286 | 66.3615924315719 | 36.1195603503211 |
| 4 | 88.9444675 | 57.8401427142857 | 66.3615924315719 | 36.1107157375382 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The authors compiled material compositions and measured critical temperatures from SuperCon and derived elemental properties. See [Hamidieh (2018), A data-driven statistical model for predicting the critical temperature of a superconductor](https://doi.org/10.1016/j.commatsci.2018.07.052). [Publisher record](https://archive.ics.uci.edu/dataset/464/superconductivty+data). |
| **Source version and coverage** | UCI accession 464 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/464/superconductivty+data) and [original download](https://archive.ics.uci.edu/static/public/464/superconductivty+data.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The two CSVs are complementary representations of the same material records in matching file order. |
| **People or units observed** | One superconducting-material entry with composition descriptors and critical temperature. |
| **Measurements and follow-up** | The two files cover the same entries in matching order. A chemical formula may occur repeatedly. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `train.csv` | `descriptors` | 21,263 × 82. One superconducting-material entry with composition descriptors and critical temperature. |
| `source.zip` → `unique_m.csv` | `compositions` | 21,263 × 88. One material composition aligned by file order with descriptors. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The descriptors summarize elemental composition. The matched critical-temperature column and formulas are preserved independently.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`descriptors`** has 0 missing cells and 66 repeated full rows after applying the declared types and missing markers.
- **`compositions`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Hamidieh (2018), A data-driven statistical model for predicting the critical temperature of a superconductor. UCI dataset DOI 10.24432/C53P47. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/464/superconductivty+data), [original study or data citation](https://doi.org/10.1016/j.commatsci.2018.07.052). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/superconductor-critical-temperature-uci-464/dataset.py")
data = load_dataset("superconductor-critical-temperature-uci-464", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
