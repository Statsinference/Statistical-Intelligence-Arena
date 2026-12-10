# Audiology (Standardized)

## Dataset overview

The codebook credits Professor Jergen at Baylor College of Medicine as the original owner, Bruce Porter as the original donor, and Ross Quinlan as the donor of the 1992 standardized release. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `audiology.standardized.data` in file order, loaded as `development_cases`. Shown columns are `age_gt_60`, `air`, `airBoneGap`, `ar_c`, `ar_u`.

| age_gt_60 | air | airBoneGap | ar_c | ar_u |
| --- | --- | --- | --- | --- |
| f | mild | f | normal | normal |
| f | moderate | f | normal | normal |
| t | mild | t | ? | absent |
| t | mild | t | ? | absent |
| t | mild | f | normal | normal |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The codebook credits Professor Jergen at Baylor College of Medicine as the original owner, Bruce Porter as the original donor, and Ross Quinlan as the donor of the 1992 standardized release. [Publisher record](https://archive.ics.uci.edu/dataset/8/audiology+standardized). |
| **Source version and coverage** | UCI accession 8 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/8/audiology+standardized) and [original download](https://archive.ics.uci.edu/static/public/8/audiology+standardized.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One standardized audiology case. |
| **Measurements and follow-up** | The original case IDs are preserved. The case files have different source scopes and are kept separate. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `audiology.standardized.data` | `development_cases` | 200 × 71. One standardized audiology case. |
| `source.zip` → `audiology.standardized.test` | `test_cases` | 26 × 71. One standardized audiology case. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** Quinlan converted the original property lists into fixed columns. For a Boolean property, `t` records a listed positive property and `f` is the default when the property is unlisted. Multi-valued properties use `?` when no value is specified. An explicit `unmeasured` category in `bone` or `speech` remains a recorded category. [Source codebook](https://archive.ics.uci.edu/ml/machine-learning-databases/audiology/audiology.standardized.names).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Field meanings.** `air` and `bone` give air- and bone-conduction categories. The four `ar_*` and `o_ar_*` fields use `normal`, `elevated`, or `absent`, and `bser` uses `normal` or `degraded`. `speech` records a speech assessment category and `tymp` records tympanometry type. The codebook lists the original short labels for response patterns without defining every abbreviation.

**Checks and findings.**

- **`development_cases`** has 291 missing cells (including `bser` 196, `bone` 75, `speech` 6) and 0 repeated full rows after applying the declared types and missing markers.
- **`test_cases`** has 26 missing cells (including `bser` 26) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Credit Professor Jergen at Baylor College of Medicine as the original owner, as requested by the codebook. Cite Ross Quinlan for the standardized release. UCI dataset DOI 10.24432/C5TP4R. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/8/audiology+standardized). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/audiology-standardized-uci-8/dataset.py")
data = load_dataset("audiology-standardized-uci-8", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
