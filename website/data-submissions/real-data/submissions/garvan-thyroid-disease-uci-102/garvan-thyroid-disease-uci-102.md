# Thyroid Disease — Garavan Discordant Release

## Dataset overview

Garavan Institute thyroid referrals were supplied by Ross Quinlan. This package covers the provider’s discordant classification release. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `dis.data` in file order, loaded as `discordant_data`. Shown columns are `age`, `sex`, `on thyroxine`, `query on thyroxine`, `on antithyroid medication`.

| age | sex | on thyroxine | query on thyroxine | on antithyroid medication |
| --- | --- | --- | --- | --- |
| 41 | F | f | f | f |
| 23 | F | f | f | f |
| 46 | M | f | f | f |
| 70 | F | t | f | f |
| 70 | F | f | f | f |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Garavan Institute thyroid referrals were supplied by Ross Quinlan. This package covers the provider’s discordant classification release. [Publisher record](https://archive.ics.uci.edu/dataset/102/thyroid+disease). |
| **Source version and coverage** | UCI accession 102 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/102/thyroid+disease) and [original download](https://archive.ics.uci.edu/static/public/102/thyroid+disease.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The source archive contains several related thyroid releases. This definition covers the two files for the discordant classification task. |
| **People or units observed** | One thyroid referral record in the provider’s discordant classification release, which contains both classes. |
| **Measurements and follow-up** | A source cell combines the discordance class and a case-number token. The files retain their original groupings and character codes. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `dis.data` | `discordant_data` | 2,800 × 30. One thyroid referral record in the provider’s discordant classification release, which contains both classes. |
| `source.zip` → `dis.test` | `discordant_test` | 972 × 30. One thyroid referral record in the provider’s discordant classification release, which contains both classes. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The archive gives `discordant` and `negative` as the labels for the `dis` classification task. The final cell in these files consists of the class name with a period, a vertical bar separator, and the source record-number token. For example, `negative.|3733` has class `negative` and record token `3733`. The output retains the original cell in `class_and_case_id`. [Source codebook](https://archive.ics.uci.edu/ml/machine-learning-databases/thyroid-disease/dis.names).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names. The class and case ID share one source field and are retained together.

**Laboratory fields.** Each `measured` flag uses `t` for measured and `f` for not measured. The paired results are TSH (thyroid-stimulating hormone), T3 (triiodothyronine), TT4 (total thyroxine), T4U (thyroxine uptake), FTI (free thyroxine index), and TBG (thyroxine-binding globulin). All TBG flags are `f` and values are `?` in both files. The codebook leaves laboratory units unspecified.

**Checks and findings.**

- **`discordant_data`** has 4,556 missing cells (including `TBG` 2,800, `T3` 585, `T4U` 297) and 0 repeated full rows after applying the declared types and missing markers.
- **`discordant_test`** has 1,508 missing cells (including `TBG` 972, `T3` 184, `T4U` 90) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Thyroid Disease archive, dis.names. UCI dataset DOI 10.24432/C5D010. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/102/thyroid+disease). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/garvan-thyroid-disease-uci-102/dataset.py")
data = load_dataset("garvan-thyroid-disease-uci-102", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
