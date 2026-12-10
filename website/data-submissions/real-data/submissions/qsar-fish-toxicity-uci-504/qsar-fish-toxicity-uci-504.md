# QSAR fish toxicity

## Dataset overview

The release links calculated chemical descriptors to acute toxicity measurements for fathead minnows. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `qsar_fish_toxicity.csv` in file order, loaded as `chemicals`. Shown columns are `CIC0`, `SM1_Dz(Z)`, `GATS1i`, `NdsCH`, `NdssC`.

| CIC0 | SM1_Dz(Z) | GATS1i | NdsCH | NdssC |
| --- | --- | --- | --- | --- |
| 3.26 | 0.829 | 1.676 | 0 | 1 |
| 2.189 | 0.58 | 0.863 | 0 | 0 |
| 2.125 | 0.638 | 0.831 | 0 | 0 |
| 3.027 | 0.331 | 1.472 | 1 | 0 |
| 2.094 | 0.827 | 0.86 | 0 | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The release links calculated chemical descriptors to acute toxicity measurements for fathead minnows. [Publisher record](https://archive.ics.uci.edu/dataset/504/qsar+fish+toxicity). |
| **Source version and coverage** | UCI accession 504 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/504/qsar+fish+toxicity) and [original download](https://archive.ics.uci.edu/static/public/504/qsar+fish+toxicity.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One chemical with a reported 96-hour fathead minnow acute toxicity endpoint. |
| **Measurements and follow-up** | Each row represents a chemical rather than a fish. The published file includes no assay-run identifier. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `qsar_fish_toxicity.csv` | `chemicals` | 908 × 7. One chemical with a reported 96-hour fathead minnow acute toxicity endpoint. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The six predictors are structure-derived descriptors. The response is the 96-hour median lethal concentration for fathead minnows (*Pimephales promelas*) on the published `-log10(mol/L)` scale. The UCI table contains one row per chemical and supplies no identifiers for chemicals, fish, or assay runs. [Study](https://doi.org/10.1080/1062936X.2015.1018938) · [Descriptor definitions](https://www.alvascience.com/model-fathead-minnow/)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`chemicals`** has 0 missing cells and 1 repeated full row after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI QSAR fish toxicity source documentation. UCI dataset DOI 10.24432/C5JG7B. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/504/qsar+fish+toxicity). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/qsar-fish-toxicity-uci-504/dataset.py")
data = load_dataset("qsar-fish-toxicity-uci-504", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
