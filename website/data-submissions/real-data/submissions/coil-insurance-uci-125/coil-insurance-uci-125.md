# Insurance Company Benchmark (COIL 2000)

## Dataset overview

The COIL challenge files record Dutch insurance customers, with product information and aggregated demographic attributes. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `ticdata2000.txt` in file order, loaded as `labelled_customers`. Shown columns are `MOSTYPE`, `MAANTHUI`, `MGEMOMV`, `MGEMLEEF`, `MOSHOOFD`.

| MOSTYPE | MAANTHUI | MGEMOMV | MGEMLEEF | MOSHOOFD |
| --- | --- | --- | --- | --- |
| 33 | 1 | 3 | 2 | 8 |
| 37 | 1 | 2 | 2 | 8 |
| 37 | 1 | 2 | 2 | 8 |
| 9 | 1 | 3 | 3 | 3 |
| 40 | 1 | 4 | 2 | 10 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The COIL challenge files record Dutch insurance customers, with product information and aggregated demographic attributes. [Publisher record](https://archive.ics.uci.edu/dataset/125/insurance+company+benchmark+coil+2000). |
| **Source version and coverage** | UCI accession 125 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/125/insurance+company+benchmark+coil+2000) and [original download](https://archive.ics.uci.edu/static/public/125/insurance+company+benchmark+coil+2000.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The provider supplies paired evaluation records and labels, as well as a separate labelled customer file. |
| **People or units observed** | One customer record with the caravan policy indicator. |
| **Measurements and follow-up** | Customer rows do not include a cross-file customer ID. The evaluation labels align by the source’s row order. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `ticdata2000.txt` | `labelled_customers` | 5,822 × 86. One customer record with the caravan policy indicator. |
| `source.zip` → `ticeval2000.txt` | `evaluation_customers` | 4,000 × 85. One customer record in the provider evaluation file. |
| `source.zip` → `tictgts2000.txt` | `evaluation_labels` | 4,000 × 1. One policy indicator, aligned by position to evaluation_customers. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** Attributes derived from postal areas are area summaries. The caravan insurance code is a policy indicator, and the three files preserve their original roles.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`labelled_customers`** has 0 missing cells and 602 repeated full rows after applying the declared types and missing markers.
- **`evaluation_customers`** has 0 missing cells and 307 repeated full rows after applying the declared types and missing markers.
- **`evaluation_labels`** has 0 missing cells and 3,998 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Van der Putten and van Someren (2000), CoIL Challenge 2000. UCI dataset DOI 10.24432/C5630S. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/125/insurance+company+benchmark+coil+2000). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/coil-insurance-uci-125/dataset.py")
data = load_dataset("coil-insurance-uci-125", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
