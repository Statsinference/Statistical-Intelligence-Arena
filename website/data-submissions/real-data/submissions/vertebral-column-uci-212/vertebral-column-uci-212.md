# Vertebral Column

## Dataset overview

Biomechanical measurements describe orthopedic patients assessed for lumbar or pelvic conditions. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `column_2C_weka.arff` in file order, loaded as `binary_labels`. Shown columns are `pelvic_incidence`, `pelvic_tilt`, `lumbar_lordosis_angle`, `sacral_slope`, `pelvic_radius`.

| pelvic_incidence | pelvic_tilt | lumbar_lordosis_angle | sacral_slope | pelvic_radius |
| --- | --- | --- | --- | --- |
| 63.0278175 | 22.55258597 | 39.60911701 | 40.47523153 | 98.67291675 |
| 39.05695098 | 10.06099147 | 25.01537822 | 28.99595951 | 114.4054254 |
| 68.83202098 | 22.21848205 | 50.09219357 | 46.61353893 | 105.9851355 |
| 69.29700807 | 24.65287791 | 44.31123813 | 44.64413017 | 101.8684951 |
| 49.71285934 | 9.652074879 | 28.317406 | 40.06078446 | 108.1687249 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Henrique da Mota assembled the records at the Group of Applied Research in Orthopaedics (GARO), Centre Médico-Chirurgical de Réadaptation des Massues, Lyon, France. [Publisher record](https://archive.ics.uci.edu/dataset/212/vertebral-column) |
| **Source version and coverage** | UCI accession 212 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/212/vertebral+column) and [original download](https://archive.ics.uci.edu/static/public/212/vertebral+column.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | Binary and three-class views cover the same orthopedic sample, with different outcome encodings. |
| **People or units observed** | One orthopedic patient’s biomechanical measurements and a clinical class. |
| **Measurements and follow-up** | The two source views carry six measured biomechanical variables and alternate clinical labels on the same patient sample. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `column_2C_weka.arff` | `binary_labels` | 310 × 7. One orthopedic patient’s biomechanical measurements and a clinical class. |
| `source.zip` → `column_3C_weka.arff` | `three_classes` | 310 × 7. One orthopedic patient’s biomechanical measurements and a clinical class. |

**Record identifiers and links.** The six measurements agree row by row between the two ARFF files. Use their shared row position, recorded here as `_record_id`, to match the 310 records. The binary label `Abnormal` combines 60 `Hernia` and 150 `Spondylolisthesis` records. The 100 `Normal` labels agree across the views.

### Preparation and data notes

**Upstream preparation.** The field dictionary defines the four angles in degrees and distinguishes pelvic radius, a length reported in millimetres in the biomechanical reference, from the vertebral slip measure. The UCI archive gives no acquisition protocol or slip scale. The two headerless `.dat` files carry the same records with measurements rounded to two decimal places and abbreviated labels. The analysis tables use the higher-precision ARFF files. [Publisher archive](https://archive.ics.uci.edu/static/public/212/vertebral+column.zip) · [Biomechanical definitions](https://pmc.ncbi.nlm.nih.gov/articles/PMC3175929/) · [GARO case study](https://www.inescporto.pt/~jsc/publications/conferences/2011AjalmarIbPRIA.pdf)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`binary_labels`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`three_classes`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Vertebral Column source documentation. UCI dataset DOI 10.24432/C5K89B. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/212/vertebral+column). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/vertebral-column-uci-212/dataset.py")
data = load_dataset("vertebral-column-uci-212", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
