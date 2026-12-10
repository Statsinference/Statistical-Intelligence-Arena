# Bank Marketing

## Dataset overview

A Portuguese bank collected records of telephone marketing campaigns for term deposits. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `bank.zip → bank-full.csv` in file order, loaded as `bank_full`. Shown columns are `age`, `job`, `marital`, `education`, `default`.

| age | job | marital | education | default |
| --- | --- | --- | --- | --- |
| 58 | management | married | tertiary | no |
| 44 | technician | single | secondary | no |
| 33 | entrepreneur | married | secondary | no |
| 47 | blue-collar | married | unknown | no |
| 33 | unknown | single | unknown | no |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | A Portuguese bank recorded telephone campaigns for term deposits. The two releases have separate papers. [Moro, Laureano and Cortez (2011)](https://hdl.handle.net/1822/14838) and [Moro, Cortez and Rita (2014)](https://doi.org/10.1016/j.dss.2014.03.001). |
| **Source version and coverage** | UCI accession 222 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/222/bank+marketing) and [original download](https://archive.ics.uci.edu/static/public/222/bank+marketing.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The full files cover May 2008 through November 2010 in date order. Each small file samples its corresponding full file. The release supplies no key for matching records between full files. |
| **People or units observed** | One banking campaign contact record in this provider file. |
| **Measurements and follow-up** | A client may receive several contacts. The release supplies no public customer key. The last call’s final duration becomes available after the call and has a later measurement time than any pre-call prediction. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `bank.zip` → `bank-full.csv` | `bank_full` | 45,211 × 17. One banking campaign contact record in this provider file. |
| `source.zip` → `bank.zip` → `bank.csv` | `bank_sample` | 4,521 × 17. One banking campaign contact record in this provider file. |
| `source.zip` → `bank-additional.zip` → `bank-additional/bank-additional-full.csv` | `bank_additional_full` | 41,188 × 21. One banking campaign contact record in this provider file. |
| `source.zip` → `bank-additional.zip` → `bank-additional/bank-additional.csv` | `bank_additional_sample` | 4,119 × 21. One banking campaign contact record in this provider file. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The bank files use `pdays=-1` for no prior contact. The bank-additional files use `pdays=999` and add five national indicators published by Banco de Portugal.

**This contribution.** Loads both full files and both samples in source order. Literal `unknown` categories and prior-contact codes are preserved.

**Checks and findings.**

- **`bank_full`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`bank_sample`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`bank_additional_full`** has 0 missing cells and 12 repeated full rows after applying the declared types and missing markers.
- **`bank_additional_sample`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Moro, Laureano and Cortez (2011) for the bank files and Moro, Cortez and Rita (2014) for the bank-additional files. UCI dataset DOI 10.24432/C5K306. |
| **Documentation** | The archive includes `bank-names.txt` and `bank-additional-names.txt` with separate codebooks. [UCI file list and download](https://archive.ics.uci.edu/dataset/222/bank+marketing). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/bank-marketing-uci-222/dataset.py")
data = load_dataset("bank-marketing-uci-222", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
