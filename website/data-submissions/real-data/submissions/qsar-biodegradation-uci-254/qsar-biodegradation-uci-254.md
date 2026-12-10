# QSAR biodegradation

## Dataset overview

The author release pairs molecular descriptors with experimentally established ready-biodegradability classes. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `biodeg.csv` in file order, loaded as `chemicals`. Shown columns are `SpMax_L`, `J_Dz(e)`, `nHM`, `F01[N-N]`, `F04[C-N]`.

| SpMax_L | J_Dz(e) | nHM | F01[N-N] | F04[C-N] |
| --- | --- | --- | --- | --- |
| 3.919 | 2.6909 | 0 | 0 | 0 |
| 4.17 | 2.1144 | 0 | 0 | 0 |
| 3.932 | 3.2512 | 0 | 0 | 0 |
| 3 | 2.7098 | 0 | 0 | 0 |
| 4.236 | 3.3944 | 0 | 0 | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The author release pairs molecular descriptors with experimentally established ready-biodegradability classes. See [Mansouri et al. (2013), Quantitative Structure–Activity Relationship Models for Ready Biodegradability of Chemicals](https://doi.org/10.1021/ci4000213). [Publisher record](https://archive.ics.uci.edu/dataset/254/qsar+biodegradation). |
| **Source version and coverage** | UCI accession 254 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/254/qsar+biodegradation) and [original download](https://archive.ics.uci.edu/static/public/254/qsar+biodegradation.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One chemical with a reported ready-biodegradability class. |
| **Measurements and follow-up** | One row represents a characterized chemical. Descriptors are computed from structure, while the class is experimental. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `biodeg.csv` | `chemicals` | 1,055 × 42. One chemical with a reported ready-biodegradability class. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The source file does not include chemical IDs or independent test dates. Experimental classes are retained as published.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`chemicals`** has 0 missing cells and 3 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Mansouri et al. (2013), Quantitative Structure–Activity Relationship Models for Ready Biodegradability of Chemicals. UCI dataset DOI 10.24432/C5H60M. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/254/qsar+biodegradation), [original study or data citation](https://doi.org/10.1021/ci4000213). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/qsar-biodegradation-uci-254/dataset.py")
data = load_dataset("qsar-biodegradation-uci-254", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
