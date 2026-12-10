# South German Credit

## Dataset overview

The corrected release describes actual South German credit contracts from 1973–1975, with bad credits oversampled. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `SouthGermanCredit.asc` in file order, loaded as `loans`. Shown columns are `laufkont`, `laufzeit`, `moral`, `verw`, `hoehe`.

| laufkont | laufzeit | moral | verw | hoehe |
| --- | --- | --- | --- | --- |
| 1 | 18 | 4 | 2 | 1049 |
| 1 | 9 | 4 | 0 | 2799 |
| 2 | 12 | 2 | 9 | 841 |
| 1 | 12 | 4 | 0 | 2122 |
| 1 | 12 | 4 | 0 | 2171 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The corrected release describes actual South German credit contracts from 1973–1975, with bad credits oversampled. [Publisher record](https://archive.ics.uci.edu/dataset/573/south+german+credit+update). |
| **Source version and coverage** | UCI accession 573 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/573/south+german+credit+update) and [original download](https://archive.ics.uci.edu/static/public/573/south+german+credit+update.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | UCI 573 corrects the documentation and encodings of the same underlying pool of contracts used in [Statlog German Credit (UCI 144)](https://archive.ics.uci.edu/dataset/144/statlog+german+credit+data). The released variables and codes require the South German documentation. [Grömping (2019)](https://www1.bht-berlin.de/FB_II/reports/Report-2019-004.pdf). |
| **People or units observed** | One credit contract in the corrected South German release. |
| **Measurements and follow-up** | Each row is a contract from 1973–1975. The archive supplies neither person identifiers nor contract dates. `kredit=0` denotes bad credit (300 records) and `kredit=1` good credit (700 records), reflecting the stratified sampling design. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `SouthGermanCredit.asc` | `loans` | 1,000 × 21. One credit contract in the corrected South German release. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The reported amounts in DM reflect an undisclosed monotone transformation. `famges` combines sex and marital status. Code 2 can represent a single man or a non-single woman, which prevents full recovery of either variable from the joint code.

**This contribution.** Loads `SouthGermanCredit.asc` in source order with the original German headers and numeric codes.

**Checks and findings.** **`loans`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Grömping (2019), South German Credit Data: Correcting a Widely Used Data Set. UCI dataset DOI 10.24432/C5QG88. |
| **Documentation** | The provider archive includes `codetable.txt` and `read_SouthGermanCredit.R`. [UCI archive](https://archive.ics.uci.edu/static/public/573/south+german+credit+update.zip) and [Grömping technical report](https://www1.bht-berlin.de/FB_II/reports/Report-2019-004.pdf). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/south-german-credit-uci-573/dataset.py")
data = load_dataset("south-german-credit-uci-573", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
