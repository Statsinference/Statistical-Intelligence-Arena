# Iranian Churn

## Dataset overview

The release sampled subscribers from an Iranian telecommunications company database during a 12-month period. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `Customer Churn.csv` in file order, loaded as `records`. Shown columns are `Call  Failure`, `Complains`, `Subscription  Length`, `Charge  Amount`, `Seconds of Use`.

| Call  Failure | Complains | Subscription  Length | Charge  Amount | Seconds of Use |
| --- | --- | --- | --- | --- |
| 8 | 0 | 38 | 0 | 4370 |
| 0 | 0 | 39 | 0 | 318 |
| 10 | 0 | 37 | 0 | 2453 |
| 10 | 0 | 38 | 0 | 4198 |
| 3 | 0 | 38 | 0 | 2393 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The release sampled subscribers from an Iranian telecommunications company database during a 12-month period. [Publisher record](https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset). |
| **Source version and coverage** | UCI accession 563 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset) and [original download](https://archive.ics.uci.edu/static/public/563/iranian+churn+dataset.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One subscriber in a telecom customer sample. |
| **Measurements and follow-up** | The publisher summarizes predictor information from months 1 through 9. Churn is the customer’s state at the end of month 12, after the three-month planning gap. The archive contains no dates or customer ID column. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `Customer Churn.csv` | `records` | 3,150 × 14. One subscriber in a telecom customer sample. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The charge field is an ordinal band. UCI describes bands 0–9, while seven rows contain code 10. The release gives neither charge band cutoffs nor a customer-value formula. The five `Age` values correspond one-to-one to `Age Group` and the codebook does not define these values as exact ages or supply group boundaries.

**This contribution.** Reads all 14 columns in source order, retaining the doubled spaces in two source headers.

**Checks and findings.** **`records`** has 0 missing cells and 300 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Iranian Churn dataset documentation. UCI dataset DOI 10.24432/C5JW3Z. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/iranian-churn-uci-563/dataset.py")
data = load_dataset("iranian-churn-uci-563", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
