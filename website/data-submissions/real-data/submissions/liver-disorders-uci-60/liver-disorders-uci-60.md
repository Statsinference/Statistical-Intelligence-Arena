# Liver Disorders

## Dataset overview

BUPA Medical Research supplied blood tests and alcohol consumption records for male participants. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `bupa.data` in file order, loaded as `records`. Shown columns are `mcv`, `alkphos`, `sgpt`, `sgot`, `gammagt`.

| mcv | alkphos | sgpt | sgot | gammagt |
| --- | --- | --- | --- | --- |
| 85 | 92 | 45 | 27 | 31 |
| 85 | 64 | 59 | 32 | 23 |
| 86 | 54 | 33 | 16 | 54 |
| 91 | 78 | 34 | 24 | 36 |
| 87 | 70 | 12 | 28 | 10 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | BUPA Medical Research supplied blood tests and alcohol consumption records for male participants. [Publisher record](https://archive.ics.uci.edu/dataset/60/liver+disorders). |
| **Source version and coverage** | UCI accession 60 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/60/liver+disorders) and [original download](https://archive.ics.uci.edu/static/public/60/liver+disorders.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One male participant with blood tests and reported alcohol consumption. |
| **Measurements and follow-up** | The original selector field records the donor's partition. No liver diagnosis field is provided. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `bupa.data` | `records` | 345 × 7. One male participant with blood tests and reported alcohol consumption. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The blood tests are measured values. The drinks field is reported consumption, and the selector is a source file attribute.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`records`** has 0 missing cells and 4 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Liver Disorders source documentation. UCI dataset DOI 10.24432/C54G67. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/60/liver+disorders). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/liver-disorders-uci-60/dataset.py")
data = load_dataset("liver-disorders-uci-60", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
