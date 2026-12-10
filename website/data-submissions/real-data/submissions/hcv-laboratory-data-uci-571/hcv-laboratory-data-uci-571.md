# HCV data

## Dataset overview

The release combines laboratory and demographic records for blood donors and hepatitis C patients. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `hcvdat0.csv` in file order, loaded as `records`. Shown columns are `source_row`, `Category`, `Age`, `Sex`, `ALB`.

| source_row | Category | Age | Sex | ALB |
| --- | --- | --- | --- | --- |
| 1 | 0=Blood Donor | 32 | m | 38.5 |
| 2 | 0=Blood Donor | 32 | m | 38.5 |
| 3 | 0=Blood Donor | 32 | m | 46.9 |
| 4 | 0=Blood Donor | 32 | m | 43.2 |
| 5 | 0=Blood Donor | 32 | m | 39.2 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The release combines laboratory and demographic records for blood donors and hepatitis C patients. See [Hoffmann et al. (2018), Using machine learning techniques to generate laboratory diagnostic pathways](https://doi.org/10.21037/jlpm.2018.06.01). [Publisher record](https://archive.ics.uci.edu/dataset/571/hcv+data). |
| **Source version and coverage** | UCI accession 571 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/571/hcv+data) and [original download](https://archive.ics.uci.edu/static/public/571/hcv+data.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One blood donor or hepatitis C patient. |
| **Measurements and follow-up** | Each row is a clinical record. The initial unlabeled column is named `source_row` here. UCI describes it as patient ID/number. The files do not establish that it can link patients across releases. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `hcvdat0.csv` | `records` | 615 × 14. One blood donor or hepatitis C patient. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The released `Category` values are `0=Blood Donor`, `0s=suspect Blood Donor`, `1=Hepatitis`, `2=Fibrosis`, and `3=Cirrhosis`. Al-Mekhlafi, Klawitter and Klawonn describe the suspect-donor group as blood donors with suspected liver disease. The 2018 study describes a 73-patient clinical study. The public CSV includes blood donors as well. [2018 study](https://doi.org/10.21037/jlpm.2018.06.01), [Al-Mekhlafi et al., Table 1 and Methods](https://doi.org/10.1515/labmed-2024-0051).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names. The unlabelled CSV index column is named `source_row`.

**Laboratory units.** Using the analysis of this UCI dataset coauthored by data creator Frank Klawonn, `ALB` and `PROT` are in g/L, `ALP`, `ALT`, `AST`, and `GGT` in U/L, `BIL` and `CREA` in µmol/L, `CHE` in kU/L, and `CHOL` in mmol/L. The CSV and UCI field table omit units. The reference-interval paper for a modified version labels `CHOL` differently, and the reflimR manual for its 612-row subset labels `PROT` differently. [Al-Mekhlafi et al., Table 1](https://doi.org/10.1515/labmed-2024-0051), [reference-interval paper, Table 1](https://doi.org/10.1515/labmed-2024-0076), [reflimR manual](https://cran.r-project.org/web/packages/reflimR/refman/reflimR.html#livertests).

**Checks and findings.** **`records`** has 31 missing cells (including `ALP` 18, `CHOL` 10, `PROT` 1) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Hoffmann et al. (2018), Using machine learning techniques to generate laboratory diagnostic pathways. UCI dataset DOI 10.24432/C5D612. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/571/hcv+data), [original study or data citation](https://doi.org/10.21037/jlpm.2018.06.01). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/hcv-laboratory-data-uci-571/dataset.py")
data = load_dataset("hcv-laboratory-data-uci-571", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
