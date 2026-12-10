# Labour Inspection Checklist Dataset

## Dataset overview

The Norwegian Labour Inspection Authority released mainland inspections conducted from January 2012 to June 2019. The records support comparisons of checklist use and observed non-compliance across organizational characteristics. This contribution packages the released tables.

### Data preview (first five rows)

First five source records from `LICD.csv` in file order, loaded as `inspections`. Shown columns are `Industry Main Area Code`, `Industry Code`, `Business Age`, `Number of Employees`, `NonCompliance`.

| Industry Main Area Code | Industry Code | Business Age | Number of Employees | NonCompliance |
| --- | --- | --- | --- | --- |
| Q | 88 | 23 | 7 | 1 |
| Q | 88 | 162 | 6 | 1 |
| Q | 88 | 163 | 8 | 0 |
| Q | 88 | 16 | 10 | 1 |
| J | 62 | 81 | 46 | 1 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The Norwegian Labour Inspection Authority released mainland inspections conducted from January 2012 to June 2019. See [Flogard (2022), Labour Inspection Checklist Dataset, DataverseNO, version 1.1](https://doi.org/10.18710/7U6TZP). [Publisher record](https://dataverse.no/dataset.xhtml?persistentId=doi:10.18710/7U6TZP). |
| **Source version and coverage** | DataverseNO version 1.1, DOI 10.18710/7U6TZP. See the [release page](https://dataverse.no/dataset.xhtml?persistentId=doi:10.18710/7U6TZP) and [original download](https://dataverse.no/api/access/datafile/164372). The package reads `LICD.csv`. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One inspection performed by the Norwegian Labour Inspection Authority. |
| **Measurements and follow-up** | A row is an inspection, with organizational and fiscal information. `Checklist ID` identifies the checklist instrument used. The provider distinguishes it from the `NonCompliance` result. There is no released employer ID for linking inspections of the same organization. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `LICD.csv` | `inspections` | 63,634 × 581. One inspection performed by the Norwegian Labour Inspection Authority. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The provider translated the column labels into English. Its overview counts 575 features plus two targets, while the file-level section of the [provider README](https://dataverse.no/api/access/datafile/164379) describes 12 named columns and 569 additional fiscal columns. The deposited CSV follows the 581-column file count. The overview does not identify which four columns its earlier count excludes. The CSV uses `NULL` for missing observations.

**This contribution.** Reads all 581 source positions in file order and verifies the original CSV header. The 11 repeated header strings each have two separate columns, with `.1` identifying the second occurrence in the package.

**Repeated headers.** Positions below are one-based and exclude `_record_id`. The reader checks the full original header before assigning the suffix to the second occurrence. The fiscal definitions of the pairs are not verified.

| First source column | Second source column | Original header (second output adds `.1`) |
| ---: | ---: | --- |
| 28 | 493 | `Other operating income` |
| 218 | 466 | `TOTAL EQUITY AND LIABILITIES` |
| 264 | 269 | `Total fixed assets` |
| 337 | 349 | `Shares and shares (incl.  shares and shares measured at cost)` |
| 356 | 391 | `Transfer of additional provisions from other insurance companies/pension companies` |
| 373 | 425 | `Effective share of gains and losses on hedging instruments in cash flow hedging` |
| 376 | 394 | `Gains and losses on financial assets available for sale` |
| 386 | 460 | `Change in technical provisions for the non-life insurance business` |
| 388 | 406 | `Change in reinsurance share of the premiere reserve` |
| 393 | 407 | `Other technical provisions for the non-life insurance business` |
| 432 | 435 | `Change in reinsurance share of compensation provisions` |

**Checks and findings.** **`inspections`** has 33,545,438 missing cells (including `result of technical accounts for non-life insurance` 63,634, `result of technical accounting prior to safety provisions` 63,634, `Write-down of financial assets` 63,634) and 491 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) per the provider. Cite Flogard (2022), Labour Inspection Checklist Dataset, DataverseNO, version 1.1. |
| **Documentation** | [Provider dataset page and documentation](https://dataverse.no/dataset.xhtml?persistentId=doi:10.18710/7U6TZP), [original study or data citation](https://doi.org/10.18710/7U6TZP), [Provider readme](https://dataverse.no/api/access/datafile/164379), [Provider documentation](https://dataverse.no/api/access/datafile/164437). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/norway-labour-inspection-checklists/dataset.py")
data = load_dataset("norway-labour-inspection-checklists", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
