# In-Vehicle Coupon Recommendation

## Dataset overview

Participants answered Amazon Mechanical Turk questionnaires about whether they would accept an offered coupon in a stated driving scenario. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `in-vehicle-coupon-recommendation.csv` in file order, loaded as `responses`. Shown columns are `destination`, `passanger`, `weather`, `temperature`, `time`.

| destination | passanger | weather | temperature | time |
| --- | --- | --- | --- | --- |
| No Urgent Place | Alone | Sunny | 55 | 2PM |
| No Urgent Place | Friend(s) | Sunny | 80 | 10AM |
| No Urgent Place | Friend(s) | Sunny | 80 | 10AM |
| No Urgent Place | Friend(s) | Sunny | 80 | 2PM |
| No Urgent Place | Friend(s) | Sunny | 80 | 2PM |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Amazon Mechanical Turk respondents supplied demographic information and answered questions about hypothetical driving scenarios. The authors report accepting 652 of 752 surveys and generating 12,684 scenario answers. [Wang et al. (2017), §6.2 and Appendix B](https://jmlr.org/papers/volume18/16-003/16-003.pdf). |
| **Source version and coverage** | UCI accession 603 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/603/in+vehicle+coupon+recommendation) and [original download](https://archive.ics.uci.edu/static/public/603/in+vehicle+coupon+recommendation.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One survey response to a hypothetical driving and coupon scenario. |
| **Measurements and follow-up** | Each participant could answer several scenarios. `Y=1` includes both immediate acceptance and willingness to use the coupon before it expires. The survey gives no observed redemption outcome or public respondent key. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `in-vehicle-coupon-recommendation.csv` | `responses` | 12,684 × 26. One survey response to a hypothetical driving and coupon scenario. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The release contains driving-time threshold flags at 5, 15 and 25 minutes. The 5-minute flag is constant and the two direction flags are complements in every row.

**This contribution.** Keeps the original `passanger` header, category spellings and empty responses, including blanks in `car`.

**Checks and findings.** **`responses`** has 13,370 missing cells (including `car` 12,576, `CoffeeHouse` 217, `Restaurant20To50` 189) and 74 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Wang et al. (2017), A Bayesian Framework for Learning Rule Sets for Interpretable Classification. UCI dataset DOI 10.24432/C5GS4P. |
| **Documentation** | [Provider field descriptions](https://archive.ics.uci.edu/dataset/603/in+vehicle+coupon+recommendation) and [original study](https://jmlr.org/papers/volume18/16-003/16-003.pdf). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/in-vehicle-coupon-survey-uci-603/dataset.py")
data = load_dataset("in-vehicle-coupon-survey-uci-603", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
