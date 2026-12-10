# Default of Credit Card Clients

## Dataset overview

The data record credit-card clients in Taiwan and their billing and payment histories in 2005. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `default of credit card clients.xls (sheet 'Data')` in file order, loaded as `accounts`. Shown columns are `ID`, `LIMIT_BAL`, `SEX`, `EDUCATION`, `MARRIAGE`.

| ID | LIMIT_BAL | SEX | EDUCATION | MARRIAGE |
| --- | --- | --- | --- | --- |
| 1 | 20000 | 2 | 2 | 1 |
| 2 | 120000 | 2 | 2 | 2 |
| 3 | 90000 | 2 | 2 | 2 |
| 4 | 50000 | 2 | 2 | 1 |
| 5 | 50000 | 1 | 2 | 1 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The data record credit-card clients in Taiwan and their billing and payment histories in 2005. The UCI workbook contains 30,000 accounts. The associated paper describes an analysis of 25,000 observations. See [Yeh and Lien (2009), The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients](https://doi.org/10.1016/j.eswa.2007.12.020). [Publisher record](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients). |
| **Source version and coverage** | UCI accession 350 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) and [original download](https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One credit-card client. |
| **Measurements and follow-up** | Each account has monthly repayment status, bill amount and payment amount for April through September 2005, followed by the October default indicator. The first fields in those series are `PAY_0`, `BILL_AMT1` and `PAY_AMT1`, all for September, with the remaining fields in reverse calendar order. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `default of credit card clients.xls` (sheet 'Data') | `accounts` | 30,000 × 25. One credit-card client. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** In each repayment status field, `-1` means paid on time, `1` through `8` give the number of months overdue, and `9` means nine or more months overdue. It gives no meaning for two observed repayment codes (`-2`, `0`), three observed education codes (`0`, `5`, `6`) and observed marital status code `0`. The dictionary records those codes as undocumented.

**This contribution.** Uses the workbook’s second row as the header and reads all 30,000 accounts in file order.

**Checks and findings.** **`accounts`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Yeh and Lien (2009), The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. UCI dataset DOI 10.24432/C55S3H. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), [original study or data citation](https://doi.org/10.1016/j.eswa.2007.12.020). |
| **Reader dependencies** | In addition to `real_data`, install `python-calamine`. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```text
python -m pip install python-calamine
```

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/credit-card-default-uci-350/dataset.py")
data = load_dataset("credit-card-default-uci-350", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
