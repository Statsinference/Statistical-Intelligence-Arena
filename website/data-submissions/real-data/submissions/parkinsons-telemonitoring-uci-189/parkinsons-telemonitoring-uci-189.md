# Parkinsons Telemonitoring

## Dataset overview

A telemonitoring study collected voice recordings from people with early Parkinson’s disease during a six-month trial. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `parkinsons_updrs.data` in file order, loaded as `voice_recordings`. Shown columns are `subject#`, `age`, `sex`, `test_time`, `motor_UPDRS`.

| subject# | age | sex | test_time | motor_UPDRS |
| --- | --- | --- | --- | --- |
| 1 | 72 | 0 | 5.6431 | 28.199 |
| 1 | 72 | 0 | 12.666 | 28.447 |
| 1 | 72 | 0 | 19.681 | 28.695 |
| 1 | 72 | 0 | 25.647 | 28.905 |
| 1 | 72 | 0 | 33.642 | 29.187 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | A telemonitoring study collected voice recordings from people with early Parkinson’s disease during a six-month trial. See [Tsanas et al. (2010), Accurate telemonitoring of Parkinson’s disease progression by noninvasive speech tests](https://doi.org/10.1109/TBME.2009.2036000). [Publisher record](https://archive.ics.uci.edu/dataset/189/parkinsons+telemonitoring). |
| **Source version and coverage** | UCI accession 189 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/189/parkinsons+telemonitoring) and [original download](https://archive.ics.uci.edu/static/public/189/parkinsons+telemonitoring.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The [Parkinsons voice dataset](../parkinsons-uci-174/parkinsons-uci-174.md) documents a separate sample. Its ZIP contains an extra copy of the telemonitoring table. |
| **People or units observed** | One voice recording associated with time since recruitment and motor score estimates. |
| **Measurements and follow-up** | subject# links repeated recordings. test_time provides elapsed days relative to recruitment. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `parkinsons_updrs.data` | `voice_recordings` | 5,875 × 22. One voice recording associated with time since recruitment and motor score estimates. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The source interpolated UPDRS scores between clinic assessments. The recorded score is not a new direct clinical exam at each vocal measurement.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`voice_recordings`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Tsanas et al. (2010), Accurate telemonitoring of Parkinson’s disease progression by noninvasive speech tests. UCI dataset DOI 10.24432/C5ZS3N. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/189/parkinsons+telemonitoring), [original study or data citation](https://doi.org/10.1109/TBME.2009.2036000). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/parkinsons-telemonitoring-uci-189/dataset.py")
data = load_dataset("parkinsons-telemonitoring-uci-189", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
