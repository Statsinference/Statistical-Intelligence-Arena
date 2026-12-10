# Dermatology

## Dataset overview

The clinicians assembled dermatology cases for distinguishing six erythemato-squamous diseases. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `dermatology.data` in file order, loaded as `records`. Shown columns are `erythema`, `scaling`, `definite-borders`, `itching`, `koebner phenomenon`.

| erythema | scaling | definite-borders | itching | koebner phenomenon |
| --- | --- | --- | --- | --- |
| 2 | 2 | 0 | 3 | 0 |
| 3 | 3 | 3 | 2 | 1 |
| 2 | 1 | 2 | 3 | 1 |
| 2 | 2 | 2 | 0 | 0 |
| 2 | 3 | 2 | 2 | 2 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The clinicians assembled dermatology cases for distinguishing six erythemato-squamous diseases. See [Güvenir, Demiröz and Ilter (1998), Learning differential diagnosis of erythemato-squamous diseases](https://doi.org/10.1016/S0933-3657(98)00040-0). [Publisher record](https://archive.ics.uci.edu/dataset/33/dermatology). |
| **Source version and coverage** | UCI accession 33 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/33/dermatology) and [original download](https://archive.ics.uci.edu/static/public/33/dermatology.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One patient with an erythemato-squamous diagnosis. |
| **Measurements and follow-up** | One record combines clinical and histopathological signs. Most signs are scored by degree. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `dermatology.data` | `records` | 366 × 35. One patient with an erythemato-squamous diagnosis. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** Patients were examined clinically, then skin samples were examined by microscopy. The examination and histopathology scores run from `0` (absent) through intermediate levels `1` and `2` to `3` (greatest degree). Family history uses `1` when at least one of these diseases was observed in the family and `0` otherwise. Age records patient age, with `?` when missing. Patient names and IDs were removed. [Source codebook](https://archive.ics.uci.edu/ml/machine-learning-databases/dermatology/dermatology.names).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Diagnosis codes.** `1` psoriasis, `2` seborrheic dermatitis, `3` lichen planus, `4` pityriasis rosea, `5` chronic dermatitis, and `6` pityriasis rubra pilaris.

**Checks and findings.** **`records`** has 8 missing cells (including `age` 8) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Güvenir, Demiröz and Ilter (1998), Learning differential diagnosis of erythemato-squamous diseases. UCI dataset DOI 10.24432/C5FK5P. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/33/dermatology), [original study or data citation](https://doi.org/10.1016/S0933-3657(98)00040-0). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/dermatology-uci-33/dataset.py")
data = load_dataset("dermatology-uci-33", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
