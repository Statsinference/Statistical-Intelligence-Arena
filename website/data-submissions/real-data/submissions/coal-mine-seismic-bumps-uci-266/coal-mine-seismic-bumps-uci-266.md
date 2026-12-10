# seismic-bumps

## Dataset overview

The dataset summarizes recorded seismic and seismoacoustic activity from two longwalls in a Polish coal mine. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `seismic-bumps.arff` in file order, loaded as `shifts`. Shown columns are `seismic`, `seismoacoustic`, `shift`, `genergy`, `gpuls`.

| seismic | seismoacoustic | shift | genergy | gpuls |
| --- | --- | --- | --- | --- |
| a | a | N | 15180 | 48 |
| a | a | N | 14720 | 33 |
| a | a | N | 8050 | 30 |
| a | a | N | 28820 | 171 |
| a | a | N | 12640 | 57 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The dataset summarizes recorded seismic and seismoacoustic activity from two longwalls in a Polish coal mine. [Publisher record](https://archive.ics.uci.edu/dataset/266/seismic+bumps). |
| **Source version and coverage** | UCI accession 266 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/266/seismic+bumps) and [original download](https://archive.ics.uci.edu/static/public/266/seismic+bumps.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One work shift on one of two mine longwalls, represented by its seismic history. |
| **Measurements and follow-up** | Each record summarizes the monitored eight-hour shift. The following shift supplies the event class. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `seismic-bumps.arff` | `shifts` | 2,584 × 19. One work shift on one of two mine longwalls, represented by its seismic history. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The monitored shift supplies the geophone and seismic bump summaries. `gdenergy` and `gdpuls` use eight-shift mean baselines as described by the authors. The seven energy-bin counts use lower-inclusive, upper-exclusive intervals in joules. An event above 10,000 J in the next shift yields `class = 1`. The public ARFF supplies no longwall identifier or calendar date. [ARFF and source notes](https://archive.ics.uci.edu/static/public/266/seismic+bumps.zip)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`shifts`** has 0 missing cells and 6 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Sikora and Wróbel, seismic-bumps source documentation. UCI dataset DOI 10.24432/C5W902. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/266/seismic+bumps). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/coal-mine-seismic-bumps-uci-266/dataset.py")
data = load_dataset("coal-mine-seismic-bumps-uci-266", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
