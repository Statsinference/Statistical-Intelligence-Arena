# Cardiotocography

## Dataset overview

The University of Porto dataset comes from fetal heart-rate and uterine contraction traces. Obstetricians provided morphology and fetal-state classifications. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `CTG.xls (sheet 'Raw Data')` in file order, loaded as `segments`. Shown columns are `FileName`, `Date`, `SegFile`, `b`, `e`.

| FileName | Date | SegFile | b | e |
| --- | --- | --- | --- | --- |
| Variab10.txt | 1996-12-01T00:00:00 | CTG0001.txt | 240 | 357 |
| Fmcs_1.txt | 1996-05-03T00:00:00 | CTG0002.txt | 5 | 632 |
| Fmcs_1.txt | 1996-05-03T00:00:00 | CTG0003.txt | 177 | 779 |
| Fmcs_1.txt | 1996-05-03T00:00:00 | CTG0004.txt | 411 | 1192 |
| Fmcs_1.txt | 1996-05-03T00:00:00 | CTG0005.txt | 533 | 1147 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The University of Porto dataset comes from fetal heart-rate and uterine contraction traces. Obstetricians provided morphology and fetal-state classifications. See [Ayres-de-Campos et al. (2000), SisPorto 2.0](https://pubmed.ncbi.nlm.nih.gov/11180199/). [Publisher record](https://archive.ics.uci.edu/dataset/193/cardiotocography). |
| **Source version and coverage** | UCI accession 193 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/193/cardiotocography) and [original download](https://archive.ics.uci.edu/static/public/193/cardiotocography.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The workbook’s Data sheet re-expresses the same measurements as temporal rates. The package uses the Raw Data worksheet. |
| **People or units observed** | One annotated fetal heart-rate segment. |
| **Measurements and follow-up** | The segment identifier names a trace segment. Several segments can share the same FileName. The sheet does not establish one independent patient per segment. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `CTG.xls` (sheet 'Raw Data') | `segments` | 2,126 × 40. One annotated fetal heart-rate segment. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** This package uses the workbook's Raw Data sheet, which retains trace identifiers and segment limits. The Data sheet contains alternate per-unit-time summaries of the same segments.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names. The workbook’s empty spacer and three footer rows are outside the segment data. Dates are read as ISO text.

**Checks and findings.** **`segments`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Ayres-de-Campos et al. (2000), SisPorto 2.0. UCI dataset DOI 10.24432/C51S4N. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/193/cardiotocography), [original study or data citation](https://pubmed.ncbi.nlm.nih.gov/11180199/). |
| **Reader dependencies** | In addition to `real_data`, install `python-calamine`. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```text
python -m pip install python-calamine
```

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/fetal-cardiotocography-uci-193/dataset.py")
data = load_dataset("fetal-cardiotocography-uci-193", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
