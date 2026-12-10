# QSAR aquatic toxicity

## Dataset overview

The release links calculated chemical descriptors to experimentally measured acute toxicity in Daphnia magna. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `qsar_aquatic_toxicity.csv` in file order, loaded as `chemicals`. Shown columns are `TPSA(Tot)`, `SAacc`, `H-050`, `MLOGP`, `RDCHI`.

| TPSA(Tot) | SAacc | H-050 | MLOGP | RDCHI |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 2.419 | 1.225 |
| 0 | 0 | 0 | 2.638 | 1.401 |
| 9.23 | 11 | 0 | 5.799 | 2.93 |
| 9.23 | 11 | 0 | 5.453 | 2.887 |
| 9.23 | 11 | 0 | 4.068 | 2.758 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The release links calculated chemical descriptors to experimentally measured acute toxicity in Daphnia magna. [Publisher record](https://archive.ics.uci.edu/dataset/505/qsar+aquatic+toxicity). |
| **Source version and coverage** | UCI accession 505 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/505/qsar+aquatic+toxicity) and [original download](https://archive.ics.uci.edu/static/public/505/qsar+aquatic+toxicity.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One chemical with a reported 48-hour Daphnia acute toxicity endpoint. |
| **Measurements and follow-up** | Each row represents a chemical rather than a single exposed organism. Replicate assay measurements and dates are not part of the table. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `qsar_aquatic_toxicity.csv` | `chemicals` | 546 × 9. One chemical with a reported 48-hour Daphnia acute toxicity endpoint. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The eight predictors are structure-derived descriptors. The measured endpoint is the 48-hour median lethal concentration for *Daphnia magna*, released as `-log10(mol/L)`. The accession’s abstract, 546-row file, and authors’ dataset page identify this release. The UCI Additional Information also mentions 908 chemicals and fathead minnow, the scope of the separate UCI 504 study. [Authors’ dataset page](https://michem.unimib.it/download/data/acute-aquatic-toxicity-to-daphnia-magna/) · [Study](https://doi.org/10.1177/026119291404200106)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`chemicals`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI QSAR aquatic toxicity dataset and original study. UCI dataset DOI 10.24432/C5SG7H. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/505/qsar+aquatic+toxicity). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/qsar-aquatic-toxicity-uci-505/dataset.py")
data = load_dataset("qsar-aquatic-toxicity-uci-505", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
