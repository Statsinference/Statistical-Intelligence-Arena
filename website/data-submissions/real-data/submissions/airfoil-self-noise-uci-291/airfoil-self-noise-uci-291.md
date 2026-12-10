# Airfoil Self-Noise

## Dataset overview

NASA Langley wind-tunnel experiments measured aerodynamic noise from two- and three-dimensional airfoil blade sections. The observations support comparisons of measured noise across blade configurations and frequency. This contribution packages the released tables.

### Data preview (first five rows)

First five source records from `airfoil_self_noise.dat` in file order, loaded as `records`. Shown columns are `frequency`, `attack-angle`, `chord-length`, `free-stream-velocity`, `suction-side-displacement-thickness`.

| frequency | attack-angle | chord-length | free-stream-velocity | suction-side-displacement-thickness |
| --- | --- | --- | --- | --- |
| 800 | 0 | 0.3048 | 71.3 | 0.00266337 |
| 1000 | 0 | 0.3048 | 71.3 | 0.00266337 |
| 1250 | 0 | 0.3048 | 71.3 | 0.00266337 |
| 1600 | 0 | 0.3048 | 71.3 | 0.00266337 |
| 2000 | 0 | 0.3048 | 71.3 | 0.00266337 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | NASA Langley wind-tunnel experiments measured aerodynamic noise from two- and three-dimensional airfoil blade sections. See [Brooks, Pope and Marcolini (1989), Airfoil Self-Noise and Prediction](https://ntrs.nasa.gov/citations/19890016302). [Publisher record](https://archive.ics.uci.edu/dataset/291/airfoil+self+noise). |
| **Source version and coverage** | UCI accession 291 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/291/airfoil+self+noise) and [original download](https://archive.ics.uci.edu/static/public/291/airfoil+self+noise.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One acoustic measurement at a frequency for a wind-tunnel test configuration. |
| **Measurements and follow-up** | The records vary in test configuration and frequency. The release does not supply a sweep or blade identifier. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `airfoil_self_noise.dat` | `records` | 1,503 × 6. One acoustic measurement at a frequency for a wind-tunnel test configuration. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The reported sound pressure is scaled. Rows from a frequency sweep may be dependent.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`records`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Brooks, Pope and Marcolini (1989), Airfoil Self-Noise and Prediction. UCI dataset DOI 10.24432/C5VW2C. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/291/airfoil+self+noise), [original study or data citation](https://ntrs.nasa.gov/citations/19890016302). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/airfoil-self-noise-uci-291/dataset.py")
data = load_dataset("airfoil-self-noise-uci-291", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
