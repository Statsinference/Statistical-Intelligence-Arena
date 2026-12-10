# Website Phishing

## Dataset overview

The authors collected phishing sites from PhishTank and legitimate sites from web directories, then encoded features of the 1,353 websites. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `PhishingData.arff` in file order, loaded as `websites`. Shown columns are `SFH`, `popUpWidnow`, `SSLfinal_State`, `Request_URL`, `URL_of_Anchor`.

| SFH | popUpWidnow | SSLfinal_State | Request_URL | URL_of_Anchor |
| --- | --- | --- | --- | --- |
| 1 | -1 | 1 | -1 | -1 |
| -1 | -1 | -1 | -1 | -1 |
| 1 | -1 | 0 | 0 | -1 |
| 1 | 0 | 1 | -1 | -1 |
| -1 | -1 | 1 | -1 | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The authors collected phishing sites from PhishTank and legitimate sites from web directories, then encoded features of the 1,353 websites. See [Abdelhamid, Ayesh and Thabtah (2014), Phishing detection based Associative Classification data mining](https://doi.org/10.1016/j.eswa.2014.03.019). [Publisher record](https://archive.ics.uci.edu/dataset/379/website+phishing). |
| **Source version and coverage** | UCI accession 379 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/379/website+phishing) and [original download](https://archive.ics.uci.edu/static/public/379/website+phishing.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One website represented by the publisher’s encoded indicators. |
| **Measurements and follow-up** | Each row represents a website feature record. The publisher does not include source URLs or observation dates in the ARFF. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `PhishingData.arff` | `websites` | 1,353 × 10. One website represented by the publisher’s encoded indicators. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** UCI documents the feature ratings as `-1` phishing-like, `0` suspicious, and `1` legitimate-like for its three-category coding. The same numeric direction labels the final `Result`, whose counts are 702 phishing, 103 suspicious, and 548 legitimate. The ARFF uses only `-1` and `1` for `age_of_domain` and separately declares `0` and `1` for the binary `having_IP_Address`. The archive supplies no separate binary IP polarity definition or per-column threshold table. [UCI release notes](https://archive.ics.uci.edu/dataset/379/website+phishing)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`websites`** has 0 missing cells and 629 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Abdelhamid, Ayesh and Thabtah (2014), Phishing detection based Associative Classification data mining. UCI dataset DOI 10.24432/C5B301. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/379/website+phishing), [original study or data citation](https://doi.org/10.1016/j.eswa.2014.03.019). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/website-phishing-uci-379/dataset.py")
data = load_dataset("website-phishing-uci-379", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
