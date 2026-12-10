# Taiwanese Bankruptcy Prediction

## Dataset overview

The Taiwan Economic Journal source records company financial indicators and bankruptcy over 1999–2009. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `data.csv` in file order, loaded as `companies`. Shown columns are `Bankrupt?`, ` ROA(C) before interest and depreciation before interest`, ` ROA(A) before interest and % after tax`, ` ROA(B) before interest and depreciation after tax`, ` Operating Gross Margin`.

| Bankrupt? |  ROA(C) before interest and depreciation before interest |  ROA(A) before interest and % after tax |  ROA(B) before interest and depreciation after tax |  Operating Gross Margin |
| --- | --- | --- | --- | --- |
| 1 | 0.370594257300249 | 0.424389446140427 | 0.40574977247176 | 0.601457213277793 |
| 1 | 0.464290937454297 | 0.53821412996075 | 0.516730017666899 | 0.610235085544617 |
| 1 | 0.426071271876371 | 0.499018752725687 | 0.472295090743616 | 0.601450006486113 |
| 1 | 0.399844001364988 | 0.451264718709115 | 0.457733283366347 | 0.583541129160121 |
| 1 | 0.465022181055916 | 0.538432184910597 | 0.522297767546443 | 0.598783493564335 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The Taiwan Economic Journal source records company financial indicators and bankruptcy over 1999–2009. [Publisher record](https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction). |
| **Source version and coverage** | UCI accession 572 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction) and [original download](https://archive.ics.uci.edu/static/public/572/taiwanese+bankruptcy+prediction.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One company observation consisting of financial ratios and bankruptcy status. |
| **Measurements and follow-up** | The Taiwan Economic Journal coverage is 1999–2009. A row is a released company observation. The CSV provides no firm ID, fiscal year, observation date, or event date. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `data.csv` | `companies` | 6,819 × 96. One company observation consisting of financial ratios and bankruptcy status. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The [UCI additional variable information](https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction) supplies financial ratio definitions X1–X95. The dictionary links them to CSV headers by meaning. Its ordering differs from the CSV. The related paper reports min–max scaling for its own 478-case analysis. Its scaling cannot be assigned to the 6,819-row CSV: 24 of the CSV’s columns contain values outside [0, 1], and no release-specific inverse scaling is published. The units in some headers document the measures, while the deposited numeric scale remains unverified.

**This contribution.** Keeps the CSV’s leading spaces in column names, printed numeric values and both similarly named liability-ratio columns. The ` Net Income Flag` is constant at 1 in the deposited rows.

**Checks and findings.** **`companies`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Taiwanese Bankruptcy Prediction dataset and linked study. UCI dataset DOI 10.24432/C5004D. |
| **Documentation** | [UCI dataset and ratio definitions](https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction) · [Liang et al., ratio appendix and related study](https://isslab.csie.ncu.edu.tw/download/publications/1.pdf). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/taiwanese-company-bankruptcy-uci-572/dataset.py")
data = load_dataset("taiwanese-company-bankruptcy-uci-572", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
