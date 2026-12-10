# Molecular Biology (Splice-junction Gene Sequences)

## Dataset overview

The source sequence fragments and annotations were drawn from GenBank primate records. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `splice.data` in file order, loaded as `sequences`. Shown columns are `class`, `instancename`.

| class | instancename |
| --- | --- |
| EI |     ATRINS-DONOR-521 |
| EI |     ATRINS-DONOR-905 |
| EI |     BABAPOE-DONOR-30 |
| EI |     BABAPOE-DONOR-867 |
| EI |     BABAPOE-DONOR-2817 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The source sequence fragments and annotations were drawn from GenBank primate records. [Publisher record](https://archive.ics.uci.edu/dataset/69/molecular+biology+splice+junction+gene+sequences). |
| **Source version and coverage** | UCI accession 69 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/69/molecular+biology+splice+junction+gene+sequences) and [original download](https://archive.ics.uci.edu/static/public/69/molecular+biology+splice+junction+gene+sequences.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One 60-character sequence window with a splice-junction annotation. |
| **Measurements and follow-up** | Each row is a fixed-length sequence window. The instance name carries a source identifier and can reflect a gene family or sequence origin. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `splice.data` | `sequences` | 3,190 × 3. One 60-character sequence window with a splice-junction annotation. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The data release includes positive junctions and annotated non-junction examples. Padding around comma-separated text is retained as delivered.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`sequences`** has 0 missing cells and 12 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Noordewier, Towell and Shavlik, Molecular Biology (Splice-junction Gene Sequences). UCI dataset DOI 10.24432/C5M888. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/69/molecular+biology+splice+junction+gene+sequences). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/primate-splice-junctions-uci-69/dataset.py")
data = load_dataset("primate-splice-junctions-uci-69", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
