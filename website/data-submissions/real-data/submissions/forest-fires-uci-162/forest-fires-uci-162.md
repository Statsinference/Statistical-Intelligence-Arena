# Forest Fires

## Dataset overview

Fire and weather records are from Montesinho Natural Park in northeastern Portugal. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `forestfires.csv` in file order, loaded as `records`. Shown columns are `X`, `Y`, `month`, `day`, `FFMC`.

| X | Y | month | day | FFMC |
| --- | --- | --- | --- | --- |
| 7 | 5 | mar | fri | 86.2 |
| 7 | 4 | oct | tue | 90.6 |
| 7 | 4 | oct | sat | 90.6 |
| 8 | 6 | mar | fri | 91.7 |
| 8 | 6 | mar | sun | 89.3 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Fire and weather records are from Montesinho Natural Park in northeastern Portugal. [Publisher record](https://archive.ics.uci.edu/dataset/162/forest+fires). |
| **Source version and coverage** | UCI accession 162 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/162/forest+fires) and [original download](https://archive.ics.uci.edu/static/public/162/forest+fires.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One recorded fire with weather, location grid and burned area. |
| **Measurements and follow-up** | The map coordinates identify grid locations. Month and weekday retain partial timing but no calendar year is present. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `forestfires.csv` | `records` | 517 × 13. One recorded fire with weather, location grid and burned area. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The four Fire Weather Index components are `FFMC` (fine fuel moisture), `DMC` (duff moisture), `DC` (drought), and `ISI` (initial spread). Temperature, relative humidity, and wind speed are detection-time readings in °C, %, and km/h. The source gives rain over the preceding 30 minutes in `mm/m2`. `area` is total area burned in hectares. The study used `log(1 + area)` during model fitting. The published CSV gives the original hectare values, including zeros. [Study](https://fileserver-az.core.ac.uk/download/pdf/55609027.pdf)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`records`** has 0 missing cells and 4 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Cortez and Morais (2007), A Data Mining Approach to Predict Forest Fires using Meteorological Data. UCI dataset DOI 10.24432/C5D88D. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/162/forest+fires). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/forest-fires-uci-162/dataset.py")
data = load_dataset("forest-fires-uci-162", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
