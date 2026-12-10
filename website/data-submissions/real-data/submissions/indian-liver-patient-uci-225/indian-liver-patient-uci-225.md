# ILPD (Indian Liver Patient Dataset)

## Dataset overview

The clinical records are from Andhra Pradesh, India, with laboratory values and recorded liver disease classification. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `Indian Liver Patient Dataset (ILPD).csv` in file order, loaded as `records`. Shown columns are `Age`, `Gender`, `TB`, `DB`, `Alkphos`.

| Age | Gender | TB | DB | Alkphos |
| --- | --- | --- | --- | --- |
| 65 | Female | 0.7 | 0.1 | 187 |
| 62 | Male | 10.9 | 5.5 | 699 |
| 62 | Male | 7.3 | 4.1 | 490 |
| 58 | Male | 1 | 0.4 | 182 |
| 72 | Male | 3.9 | 2 | 195 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The clinical records are from Andhra Pradesh, India, with laboratory values and recorded liver disease classification. [Publisher record](https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset). |
| **Source version and coverage** | UCI accession 225 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset) and [original download](https://archive.ics.uci.edu/static/public/225/ilpd+indian+liver+patient+dataset.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One patient record with liver-related blood tests. |
| **Measurements and follow-up** | Age at the top of the published scale is capped at 90. The file does not supply dates or patient identifiers. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `Indian Liver Patient Dataset (ILPD).csv` | `records` | 583 × 11. One patient record with liver-related blood tests. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The last field, Selector, denotes the stated patient group. It does not represent a sampling weight or a split created here.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`records`** has 4 missing cells (including `A/G Ratio` 4) and 13 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Ramana and Venkateswarlu, Indian Liver Patient Dataset. UCI dataset DOI 10.24432/C5D02C. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/indian-liver-patient-uci-225/dataset.py")
data = load_dataset("indian-liver-patient-uci-225", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
