# Polish Companies Bankruptcy

## Dataset overview

Company financial records and bankruptcy status were collected for Polish firms and organized by the publisher into five horizon files. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `1year.arff` in file order, loaded as `year_1`. Shown columns are `Attr1`, `Attr2`, `Attr3`, `Attr4`, `Attr5`.

| Attr1 | Attr2 | Attr3 | Attr4 | Attr5 |
| --- | --- | --- | --- | --- |
| 0.20055 | 0.37951 | 0.39641 | 2.0472 | 32.351 |
| 0.20912 | 0.49988 | 0.47225 | 1.9447 | 14.786 |
| 0.24866 | 0.69592 | 0.26713 | 1.5548 | -1.1523 |
| 0.081483 | 0.30734 | 0.45879 | 2.4928 | 51.952 |
| 0.18732 | 0.61323 | 0.2296 | 1.4063 | -7.3128 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Company financial records and bankruptcy status were collected for Polish firms and organized by the publisher into five horizon files. See [Zięba, Tomczak and Tomczak (2016), Ensemble boosted trees with synthetic features generation in application to bankruptcy prediction](https://doi.org/10.1016/j.eswa.2016.04.001). [Publisher record](https://archive.ics.uci.edu/dataset/365/polish+companies+bankruptcy+data). |
| **Source version and coverage** | UCI accession 365 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/365/polish+companies+bankruptcy+data) and [original download](https://archive.ics.uci.edu/static/public/365/polish+companies+bankruptcy+data.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | Each horizon has its own source table. Overlap across horizons cannot be resolved without company IDs. |
| **People or units observed** | One company financial statement with a 5-year bankruptcy horizon. |
| **Measurements and follow-up** | The provider’s `1year.arff` through `5year.arff` describe financial statements with bankruptcy horizons of 5, 4, 3, 2 and 1 years, respectively. The data do not include a company identifier for linking across files. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `1year.arff` | `year_1` | 7,027 × 65. One company financial statement with a 5-year bankruptcy horizon. |
| `source.zip` → `2year.arff` | `year_2` | 10,173 × 65. One company financial statement with a 4-year bankruptcy horizon. |
| `source.zip` → `3year.arff` | `year_3` | 10,503 × 65. One company financial statement with a 3-year bankruptcy horizon. |
| `source.zip` → `4year.arff` | `year_4` | 9,792 × 65. One company financial statement with a 2-year bankruptcy horizon. |
| `source.zip` → `5year.arff` | `year_5` | 5,910 × 65. One company financial statement with a 1-year bankruptcy horizon. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** Ratios and the bankruptcy indicator follow the [provider ratio dictionary](https://archive.ics.uci.edu/dataset/365/polish+companies+bankruptcy+data). Its parenthetical expressions for X48 and X49 subtract depreciation. The package preserves the ARFF values and provides the published definitions without recomputing any ratio.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`year_1`** has 5,835 missing cells (including `Attr37` 2,740, `Attr21` 1,622, `Attr27` 311) and 82 repeated full rows after applying the declared types and missing markers.
- **`year_2`** has 12,157 missing cells (including `Attr37` 4,518, `Attr21` 3,164, `Attr27` 706) and 90 repeated full rows after applying the declared types and missing markers.
- **`year_3`** has 9,888 missing cells (including `Attr37` 4,736, `Attr21` 807, `Attr27` 715) and 87 repeated full rows after applying the declared types and missing markers.
- **`year_4`** has 8,776 missing cells (including `Attr37` 4,442, `Attr27` 641, `Attr60` 614) and 82 repeated full rows after applying the declared types and missing markers.
- **`year_5`** has 4,666 missing cells (including `Attr37` 2,548, `Attr27` 391, `Attr60` 268) and 60 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Zięba, Tomczak and Tomczak (2016), Ensemble boosted trees with synthetic features generation in application to bankruptcy prediction. UCI dataset DOI 10.24432/C5F600. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/365/polish+companies+bankruptcy+data), [original study or data citation](https://doi.org/10.1016/j.eswa.2016.04.001). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/polish-companies-bankruptcy-uci-365/dataset.py")
data = load_dataset("polish-companies-bankruptcy-uci-365", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
