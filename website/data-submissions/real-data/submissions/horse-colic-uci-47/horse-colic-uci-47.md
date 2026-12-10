# Horse Colic

## Dataset overview

The veterinary release records horses evaluated for colic and includes examination, treatment and outcomes. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `horse-colic.data` in file order, loaded as `source_data`. Shown columns are `surgery`, `age`, `hospital_number`, `rectal_temperature`, `pulse`.

| surgery | age | hospital_number | rectal_temperature | pulse |
| --- | --- | --- | --- | --- |
| 2 | 1 | 530101 | 38.50 | 66 |
| 1 | 1 | 534817 | 39.2 | 88 |
| 2 | 1 | 530334 | 38.30 | 40 |
| 1 | 9 | 5290409 | 39.10 | 164 |
| 2 | 1 | 530255 | 37.30 | 104 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The veterinary release records horses evaluated for colic and includes examination, treatment and outcomes. [Publisher record](https://archive.ics.uci.edu/dataset/47/horse+colic). |
| **Source version and coverage** | UCI accession 47 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/47/horse+colic) and [original download](https://archive.ics.uci.edu/static/public/47/horse+colic.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One hospital case for a horse assessed for colic. |
| **Measurements and follow-up** | The source supplies `hospital_number` as its case number. Three numbers occur in both `source_data` and `source_test`, so the source split does not separate all hospital numbers. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `horse-colic.data` | `source_data` | 300 × 28. One hospital case for a horse assessed for colic. |
| `source.zip` → `horse-colic.test` | `source_test` | 68 × 28. One hospital case for a horse assessed for colic. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The source age grouping describes adults and horses younger than six months. The dictionary lists `1` for adult and `2` for young, while the original files contain `1` and `9`. The eventual outcome uses `1` lived, `2` died, and `3` euthanized. `surgery` records treatment received. `surgical_lesion` is a retrospective yes/no finding from operation or autopsy. Both use `1` for yes and `2` for no. [Source codebook](https://archive.ics.uci.edu/ml/machine-learning-databases/horse-colic/horse-colic.names).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Lesion codes.** Each of `lesion_code_1`, `lesion_code_2`, and `lesion_code_3` contains a complete code. The codebook gives four components within a code, covering site, type, subtype, and a specific finding. The package keeps the literal strings, including leading zeros and one six-digit all-zero value in `lesion_code_3`.

**Checks and findings.**

- **`source_data`** has 1,605 missing cells (including `nasogastric_reflux_ph` 247, `abdominocentesis_total_protein` 198, `abdominocentesis_appearance` 165) and 0 repeated full rows after applying the declared types and missing markers.
- **`source_test`** has 322 missing cells (including `nasogastric_reflux_ph` 52, `abdominocentesis_total_protein` 37, `abdominocentesis_appearance` 29) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Horse Colic source codebook. UCI dataset DOI 10.24432/C58W23. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/47/horse+colic). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/horse-colic-uci-47/dataset.py")
data = load_dataset("horse-colic-uci-47", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
