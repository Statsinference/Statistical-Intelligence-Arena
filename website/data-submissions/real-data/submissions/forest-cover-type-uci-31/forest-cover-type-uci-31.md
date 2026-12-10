# Covertype

## Dataset overview

The source maps forest cover in four wilderness areas of the Roosevelt National Forest, Colorado, using US Forest Service and USGS information. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `covtype.data.gz` in file order, loaded as `records`. Shown columns are `Elevation`, `Aspect`, `Slope`, `Horizontal_Distance_To_Hydrology`, `Vertical_Distance_To_Hydrology`.

| Elevation | Aspect | Slope | Horizontal_Distance_To_Hydrology | Vertical_Distance_To_Hydrology |
| --- | --- | --- | --- | --- |
| 2596 | 51 | 3 | 258 | 0 |
| 2590 | 56 | 2 | 212 | -6 |
| 2804 | 139 | 9 | 268 | 65 |
| 2785 | 155 | 18 | 242 | 118 |
| 2595 | 45 | 2 | 153 | -1 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The source maps forest cover in four wilderness areas of the Roosevelt National Forest, Colorado, using US Forest Service and USGS information. [Publisher record](https://archive.ics.uci.edu/dataset/31/covertype). |
| **Source version and coverage** | UCI accession 31 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/31/covertype) and [original download](https://archive.ics.uci.edu/static/public/31/covertype.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The four source wilderness areas are coded within one table. |
| **People or units observed** | One 30 m by 30 m forest cell. |
| **Measurements and follow-up** | Each record summarizes a 30 m cell. Wilderness and soil fields are indicator blocks. Geographic coordinates and observation dates are not included. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `covtype.data.gz` | `records` | 581,012 × 55. One 30 m by 30 m forest cell. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The source gives distances and elevation in metres, aspect and slope in degrees, and summer-solstice hillshade on a 0–255 index. The field dictionary maps wilderness indicators to the four named areas, soil indicators to USFS Ecological Landtype Unit codes, and the seven forest cover codes to their labels. The complete soil descriptions, including the unspecified entry for `Soil_Type15`, are in `covtype.info` inside the [publisher archive](https://archive.ics.uci.edu/static/public/31/covertype.zip). The published table supplies neither cell coordinates nor collection dates.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`records`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite UCI Covertype source documentation. UCI dataset DOI 10.24432/C50K5N. Retain the attribution to Jock A. Blackard and Colorado State University stated in `covtype.info`. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/31/covertype). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/forest-cover-type-uci-31/dataset.py")
data = load_dataset("forest-cover-type-uci-31", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
