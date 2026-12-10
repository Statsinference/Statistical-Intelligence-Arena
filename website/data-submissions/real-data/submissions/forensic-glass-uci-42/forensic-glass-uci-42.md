# Glass Identification

## Dataset overview

The forensic glass release contains refractive-index and composition measurements on glass samples from the UK Home Office Forensic Science Service. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `glass.data` in file order, loaded as `records`. Shown columns are `Id_number`, `RI`, `Na`, `Mg`, `Al`.

| Id_number | RI | Na | Mg | Al |
| --- | --- | --- | --- | --- |
| 1 | 1.52101 | 13.64 | 4.49 | 1.10 |
| 2 | 1.51761 | 13.89 | 3.60 | 1.36 |
| 3 | 1.51618 | 13.53 | 3.55 | 1.54 |
| 4 | 1.51766 | 13.21 | 3.69 | 1.29 |
| 5 | 1.51742 | 13.27 | 3.62 | 1.24 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The forensic glass release contains refractive-index and composition measurements on glass samples from the UK Home Office Forensic Science Service. [Publisher record](https://archive.ics.uci.edu/dataset/42/glass+identification). |
| **Source version and coverage** | UCI accession 42 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/42/glass+identification) and [original download](https://archive.ics.uci.edu/static/public/42/glass+identification.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One forensic glass specimen. |
| **Measurements and follow-up** | Id_number identifies a specimen in the file. The final code is glass type. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `glass.data` | `records` | 214 × 11. One forensic glass specimen. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The eight chemistry fields record each corresponding oxide as a percentage by mass. The `glass.names` codebook defines seven specimen classes, including type 4 for non-float-processed vehicle windows, with zero specimens of this class in `glass.data`. [Codebook in the publisher archive](https://archive.ics.uci.edu/static/public/42/glass+identification.zip)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`records`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Glass Identification source codebook. UCI dataset DOI 10.24432/C5WW2P. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/42/glass+identification). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/forensic-glass-uci-42/dataset.py")
data = load_dataset("forensic-glass-uci-42", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
