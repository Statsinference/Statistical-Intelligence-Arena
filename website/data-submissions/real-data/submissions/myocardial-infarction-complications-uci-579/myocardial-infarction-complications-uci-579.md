# Myocardial infarction complications

## Dataset overview

The published dataset records patients with myocardial infarction from a municipal hospital in Krasnoyarsk, Russia. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `MI.data` in file order, loaded as `records`. Shown columns are `ID`, `AGE`, `SEX`, `INF_ANAM`, `STENOK_AN`.

| ID | AGE | SEX | INF_ANAM | STENOK_AN |
| --- | --- | --- | --- | --- |
| 1 | 77 | 1 | 2 | 1 |
| 2 | 55 | 1 | 1 | 0 |
| 3 | 52 | 1 | 0 | 0 |
| 4 | 68 | 0 | 0 | 0 |
| 5 | 60 | 1 | 0 | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The published dataset records patients with myocardial infarction from a municipal hospital in Krasnoyarsk, Russia. [Publisher record](https://archive.ics.uci.edu/dataset/579/myocardial+infarction+complications). |
| **Source version and coverage** | UCI accession 579 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/579/myocardial+infarction+complications) and [original download](https://archive.ics.uci.edu/static/public/579/myocardial+infarction+complications.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One hospitalization for myocardial infarction. |
| **Measurements and follow-up** | The source case ID identifies a released record. The codebook distinguishes history, emergency-team measurements, intensive care measurements and treatments, and pain recurrence during the first hospital hours, second day and third day. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `MI.data` | `records` | 1,700 × 124. One hospitalization for myocardial infarction. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The release includes clinical complications and a coded in-hospital fatal outcome. Intensive care measurements and treatments occur after hospital entry. The table does not provide patient-level event timestamps for every field.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`records`** has 15,974 missing cells (including `KFK_BLOOD` 1,696, `IBS_NASL` 1,628, `S_AD_KBRIG` 1,076) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Golovenkin et al. (2020), Myocardial infarction complications dataset. UCI dataset DOI 10.24432/C53P5M. |
| **Documentation** | [Provider variable dictionary](https://archive.ics.uci.edu/dataset/579/myocardial+infarction+complications) · [Golovenkin et al., original study](https://pubmed.ncbi.nlm.nih.gov/33241287/). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/myocardial-infarction-complications-uci-579/dataset.py")
data = load_dataset("myocardial-infarction-complications-uci-579", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
