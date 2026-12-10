# Mice Protein Expression

## Dataset overview

The study measured cortical nuclear protein expression in control and Down syndrome mice under different treatment and behavioral conditions. Replicate measurements support analysis of within-animal and between-animal variation. This contribution packages the released tables.

### Data preview (first five rows)

First five source records from `Data_Cortex_Nuclear.xls (sheet 'Hoja1')` in file order, loaded as `measurements`. Shown columns are `MouseID`, `DYRK1A_N`, `ITSN1_N`, `BDNF_N`, `NR1_N`.

| MouseID | DYRK1A_N | ITSN1_N | BDNF_N | NR1_N |
| --- | --- | --- | --- | --- |
| 309_1 | 0.503643884 | 0.747193224 | 0.4301753 | 2.81632854 |
| 309_2 | 0.51461708 | 0.689063548 | 0.411770344 | 2.789514042 |
| 309_3 | 0.509183088 | 0.730246795 | 0.418308781 | 2.687201071 |
| 309_4 | 0.442106692 | 0.61707615 | 0.358626307 | 2.466947197 |
| 309_5 | 0.434940244 | 0.617429838 | 0.358802202 | 2.36578488 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The study measured cortical nuclear protein expression in control and Down syndrome mice under different treatment and behavioral conditions. See [Higuera, Gardiner and Cios (2015), Self-organizing feature maps identify proteins critical to learning in a mouse model of Down syndrome](https://doi.org/10.1371/journal.pone.0129126). [Publisher record](https://archive.ics.uci.edu/dataset/342/mice+protein+expression). |
| **Source version and coverage** | UCI accession 342 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/342/mice+protein+expression) and [original download](https://archive.ics.uci.edu/static/public/342/mice+protein+expression.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One protein measurement replicate from a mouse’s cortical nuclear fraction. |
| **Measurements and follow-up** | The 1,080 rows consist of 15 measurements per mouse for 72 mice. The `MouseID` prefix groups the rows belonging to an animal. Genotype, injection group and order of context exposure and shock are mouse-level attributes. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `Data_Cortex_Nuclear.xls` (sheet 'Hoja1') | `measurements` | 1,080 × 82. One protein measurement replicate from a mouse’s cortical nuclear fraction. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The study measured 77 cortical nuclear protein and protein-modification signals in 38 control and 34 trisomic mice. The eight `class` labels combine genotype, behavioral protocol and injected substance. Individual rows represent measurements within a mouse.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`measurements`** has 1,396 missing cells (including `BCL2_N` 285, `H3MeK4_N` 270, `BAD_N` 213) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Higuera, Gardiner and Cios (2015), Self-organizing feature maps identify proteins critical to learning in a mouse model of Down syndrome. UCI dataset DOI 10.24432/C50S3Z. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/342/mice+protein+expression), [original study or data citation](https://doi.org/10.1371/journal.pone.0129126). |
| **Reader dependencies** | In addition to `real_data`, install `python-calamine`. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```text
python -m pip install python-calamine
```

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/mice-protein-expression-uci-342/dataset.py")
data = load_dataset("mice-protein-expression-uci-342", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
