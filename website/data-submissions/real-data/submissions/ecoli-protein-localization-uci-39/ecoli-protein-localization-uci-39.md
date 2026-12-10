# Ecoli

## Dataset overview

The release links E. coli proteins to localization categories using SWISS-PROT accessions and sequence-derived scores. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `ecoli.data` in file order, loaded as `proteins`. Shown columns are `Sequence`, `mcg`, `gvh`, `lip`, `chg`.

| Sequence | mcg | gvh | lip | chg |
| --- | --- | --- | --- | --- |
| AAT_ECOLI | 0.49 | 0.29 | 0.48 | 0.50 |
| ACEA_ECOLI | 0.07 | 0.40 | 0.48 | 0.50 |
| ACEK_ECOLI | 0.56 | 0.40 | 0.48 | 0.50 |
| ACKA_ECOLI | 0.59 | 0.49 | 0.48 | 0.50 |
| ADI_ECOLI | 0.23 | 0.32 | 0.48 | 0.50 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The release links E. coli proteins to localization categories using SWISS-PROT accessions and sequence-derived scores. See [Nakai and Kanehisa (1991), Expert system for predicting protein localization sites in Gram-negative bacteria](https://doi.org/10.1002/prot.340110203). [Publisher record](https://archive.ics.uci.edu/dataset/39/ecoli). |
| **Source version and coverage** | UCI accession 39 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/39/ecoli) and [original download](https://archive.ics.uci.edu/static/public/39/ecoli.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One E. coli protein accession and its localization class. |
| **Measurements and follow-up** | The Sequence field identifies the released protein accession. The numeric inputs are calculated from protein sequence information. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `ecoli.data` | `proteins` | 336 × 9. One E. coli protein accession and its localization class. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** Samples are proteins, and the numerical fields are descriptors derived from their sequences.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`proteins`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Nakai and Kanehisa (1991), Expert system for predicting protein localization sites in Gram-negative bacteria. UCI dataset DOI 10.24432/C5388M. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/39/ecoli), [original study or data citation](https://doi.org/10.1002/prot.340110203). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/ecoli-protein-localization-uci-39/dataset.py")
data = load_dataset("ecoli-protein-localization-uci-39", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
