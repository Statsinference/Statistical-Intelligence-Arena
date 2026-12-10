# Online Shoppers Purchasing Intention Dataset

## Dataset overview

The source records shopping sessions including page-category activity and purchase status. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `online_shoppers_intention.csv` in file order, loaded as `sessions`. Shown columns are `Administrative`, `Administrative_Duration`, `Informational`, `Informational_Duration`, `ProductRelated`.

| Administrative | Administrative_Duration | Informational | Informational_Duration | ProductRelated |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 1 |
| 0 | 0 | 0 | 0 | 2 |
| 0 | 0 | 0 | 0 | 1 |
| 0 | 0 | 0 | 0 | 2 |
| 0 | 0 | 0 | 0 | 10 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The source records shopping sessions including page-category activity and purchase status. See [Sakar et al. (2019), Real-time prediction of online shoppers’ purchasing intention](https://doi.org/10.1007/s00521-018-3523-0). [Publisher record](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset). |
| **Source version and coverage** | UCI accession 468 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset) and [original download](https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One web shopping session in the provider sample. |
| **Measurements and follow-up** | The publisher sampled one session per distinct user over a year. The table has no public user key or timestamped clickstream. `Revenue` records whether the session ended in a transaction. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `online_shoppers_intention.csv` | `sessions` | 12,330 × 18. One web shopping session in the provider sample. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** Page counts and durations in seconds accumulate during the visit. Google Analytics provides the page-level bounce, exit and page-value measures. The release does not specify the reference window for those measures or when the released values would have been available for an in-session prediction.

**This contribution.** Loads `online_shoppers_intention.csv` in source order and preserves the Boolean spellings `TRUE` and `FALSE`.

**Checks and findings.** **`sessions`** has 0 missing cells and 125 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Sakar et al. (2019), Real-time prediction of online shoppers’ purchasing intention. UCI dataset DOI 10.24432/C5F88Q. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset), [Sakar et al. (2019)](https://doi.org/10.1007/s00521-018-3523-0) and [Katırcıoğlu (2018), Table 3.4](https://acikerisim.bahcesehir.edu.tr/server/api/core/bitstreams/039f6b43-b844-41b8-a8e7-6b92ed5bdd39/content#page=25). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/online-shoppers-purchasing-intention-dataset-uci-468/dataset.py")
data = load_dataset("online-shoppers-purchasing-intention-dataset-uci-468", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
