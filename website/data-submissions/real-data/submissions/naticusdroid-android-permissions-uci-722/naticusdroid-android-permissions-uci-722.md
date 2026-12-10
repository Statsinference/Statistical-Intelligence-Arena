# NATICUSdroid (Android Permissions)

## Dataset overview

The source collected Android applications released between 2010 and 2019 and extracted requested permission indicators. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `data.csv` in file order, loaded as `applications`. Shown columns are `android.permission.GET_ACCOUNTS`, `com.sonyericsson.home.permission.BROADCAST_BADGE`, `android.permission.READ_PROFILE`, `android.permission.MANAGE_ACCOUNTS`, `android.permission.WRITE_SYNC_SETTINGS`.

| android.permission.GET_ACCOUNTS | com.sonyericsson.home.permission.BROADCAST_BADGE | android.permission.READ_PROFILE | android.permission.MANAGE_ACCOUNTS | android.permission.WRITE_SYNC_SETTINGS |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The source collected Android applications released between 2010 and 2019 and extracted requested permission indicators. [Publisher record](https://archive.ics.uci.edu/dataset/722/naticusdroid+android+permissions+dataset). |
| **Source version and coverage** | UCI accession 722 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/722/naticusdroid+android+permissions+dataset) and [original download](https://archive.ics.uci.edu/static/public/722/naticusdroid+android+permissions+dataset.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One Android application represented by permission indicators and a source class. |
| **Measurements and follow-up** | One app is represented by a vector of permissions and a benign/malware class. The released table does not carry package names or individual release dates. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `data.csv` | `applications` | 29,332 × 87. One Android application represented by permission indicators and a source class. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The authors used Androguard to extract requested native and custom permissions. Their [NDSS poster](https://www.ndss-symposium.org/wp-content/uploads/NDSS2021posters_paper_12.pdf) describes benign apps from AndroZoo rated benign by VirusTotal and malware apps from the ArgusLab Android Malware Dataset. Permission values are `0` for absent and `1` for present. In the UCI CSV, 14,700 rows have `Result = 1`, matching the authors’ malware count. The other 14,632 rows have `Result = 0` (benign), two more than the poster’s benign count. A later study using the UCI release also reports 14,632 benign and 14,700 malware observations. The CSV supplies no app identifier to reconcile the difference from the poster. [Study](https://doi.org/10.1016/j.jisa.2020.102696) · [Independent UCI counts](https://par.nsf.gov/servlets/purl/10560324#page=9)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`applications`** has 0 missing cells and 21,841 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI NATICUSdroid release and linked study. UCI dataset DOI 10.24432/C5FS64. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/722/naticusdroid+android+permissions+dataset). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/naticusdroid-android-permissions-uci-722/dataset.py")
data = load_dataset("naticusdroid-android-permissions-uci-722", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
