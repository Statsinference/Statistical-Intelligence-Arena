# Credit Approval

## Dataset overview

The donated release contains credit-card application records. The provider masked feature names and category meanings. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `crx.data` in file order, loaded as `records`. Shown columns are `A1`, `A2`, `A3`, `A4`, `A5`.

| A1 | A2 | A3 | A4 | A5 |
| --- | --- | --- | --- | --- |
| b | 30.83 | 0 | u | g |
| a | 58.67 | 4.46 | u | g |
| a | 24.50 | 0.5 | u | g |
| b | 27.83 | 1.54 | u | g |
| b | 20.17 | 5.625 | u | g |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The donated release contains credit-card application records. The provider masked feature names and category meanings. [Publisher record](https://archive.ics.uci.edu/dataset/27/credit+approval). |
| **Source version and coverage** | UCI accession 27 contains `crx.data` and `crx.names` for the 690-record tabular release, plus `credit.lisp` and `credit.names` for a separately documented 125-example Japanese Credit Screening dataset. This contribution covers the CRX table. [UCI archive](https://archive.ics.uci.edu/static/public/27/credit+approval.zip). |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One credit application. |
| **Measurements and follow-up** | The file releases no linkage key, collection dates or application assignment mechanism. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `crx.data` | `records` | 690 × 16. One credit application. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The publisher anonymized application fields and codes. `crx.names` identifies `A16` as the class and lists 307 `+` and 383 `-` observations. The original codebook gives neither class an approval label.

**This contribution.** Loads `crx.data` in source order. Names follow the codebook. The text representation preserves leading zeros in `A11` and `A14`.

**Checks and findings.** **`records`** has 67 missing cells (including `A14` 13, `A2` 12, `A1` 12) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Credit Approval source codebook. UCI dataset DOI 10.24432/C5FS30. |
| **Documentation** | The CRX codebook documents the symbols and counts for `A16`. A later paper describes the 307 positive cases as approvals and 383 negative cases as denials. [UCI release page](https://archive.ics.uci.edu/dataset/27/credit+approval) and [later analysis, p. 3](https://sci2s.ugr.es/keel/pdf/specific/congreso/scopus66.pdf#page=3). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/credit-approval-uci-27/dataset.py")
data = load_dataset("credit-approval-uci-27", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
