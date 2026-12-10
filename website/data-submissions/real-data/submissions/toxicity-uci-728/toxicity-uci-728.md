# Toxicity

## Dataset overview

The source study investigated chemicals in an experimental toxicity assay for compounds considered in circadian rhythm research. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `data.csv` in file order, loaded as `descriptors`. Shown columns are `MATS3v`, `nHBint10`, `MATS3s`, `MATS3p`, `nHBDon_Lipinski`.

| MATS3v | nHBint10 | MATS3s | MATS3p | nHBDon_Lipinski |
| --- | --- | --- | --- | --- |
| 0.0908 | 0 | 0.0075 | 0.0173 | 0 |
| 0.0213 | 0 | 0.1144 | -0.041 | 0 |
| 0.0018 | 0 | -0.0156 | -0.0765 | 2 |
| -0.0251 | 0 | -0.0064 | -0.0894 | 3 |
| 0.0135 | 0 | 0.0424 | -0.0353 | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The source study investigated chemicals in an experimental toxicity assay for compounds considered in circadian rhythm research. [Publisher record](https://archive.ics.uci.edu/dataset/728/toxicity-2). |
| **Source version and coverage** | UCI accession 728 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/728/toxicity-2) and [original download](https://archive.ics.uci.edu/static/public/728/toxicity-2.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The full and reduced descriptor files cover the same experimental compound collection. |
| **People or units observed** | One tested compound with calculated descriptors and the recorded toxicity class. |
| **Measurements and follow-up** | Each row describes a tested compound. Both feature files retain the published classes and corresponding calculated descriptors. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `data.csv` | `descriptors` | 171 × 1204. One tested compound with calculated descriptors and the recorded toxicity class. |
| `source.zip` → `Toxicity-13F.csv` | `selected_features` | 171 × 14. One tested compound from the reduced descriptor file. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The 13-feature file is an alternate representation of the same study material, with no stable compound ID in the tables.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`descriptors`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`selected_features`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Gül et al. (2021), Structure-based design and classifications of small molecules regulating the circadian rhythm period. UCI dataset DOI 10.24432/C59313. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/728/toxicity-2). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/toxicity-uci-728/dataset.py")
data = load_dataset("toxicity-uci-728", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
