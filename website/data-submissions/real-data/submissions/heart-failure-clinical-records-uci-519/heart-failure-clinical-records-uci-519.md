# Heart Failure Clinical Records — Faisalabad Cohort

## Dataset overview

Records of 299 patients with heart failure treated in Faisalabad, Pakistan, combining clinical measurements, follow-up duration and death status. The data support research on clinical associations and survival distributions. This contribution provides the source documentation and a `dataset.py` definition that downloads and builds the complete UCI release.

### Data preview (first five rows)

First five source records of `heart_failure_clinical_records_dataset.csv` inside the provider's ZIP, loaded as the `records` table. Five of the 13 source columns are shown in file order, preserving their names and values.

| age | ejection_fraction | serum_creatinine | time | DEATH_EVENT |
| --- | --- | --- | --- | --- |
| 75 | 20 | 1.9 | 4 | 1 |
| 55 | 38 | 1.1 | 6 | 1 |
| 65 | 20 | 1.3 | 7 | 1 |
| 50 | 20 | 1.9 | 7 | 1 |
| 65 | 20 | 2.7 | 8 | 1 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Ahmad, Munir, Bhatti, Aftab and Raza studied patients admitted to the Faisalabad Institute of Cardiology and Allied Hospital in Faisalabad, Pakistan, during April–December 2015. Their study was published in 2017. These collection details come from the [original paper's Abstract and Methods](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0181001). |
| **Source version and coverage** | [UCI dataset 519](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records), DOI `10.24432/C5Z89R`. The [provider ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip) supplies one CSV; all its rows, columns and recorded follow-up endpoints are included. The download URL and expected table structure are declared in `dataset.py`. |
| **Related data** | The 2017 paper's [S1 Data](https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0181001.s001) is an earlier release of this cohort. A full-file comparison confirms the same numeric records after matching columns and disregarding row order. This definition uses the UCI copy. No other entry for this cohort was found in the real-data submissions. |
| **People or units observed** | The original study describes patients with left ventricular systolic dysfunction in NYHA classes III or IV. It does not specify recruitment sequence or sampling fractions. The CSV contains no hospital identifier or sampling weights. |
| **Measurements and follow-up** | The [study](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0181001) describes the clinical characteristics as baseline. Blood reports supplied laboratory measurements; physicians' notes supplied `smoking` and `high_blood_pressure`. Individual measurement dates are absent. `time` records 4–285 days of follow-up and is read with `DEATH_EVENT`: 1 for death and 0 for censoring. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

The provider's ZIP is cached as `source.zip`, the name used by both `Download.name` and `TableSpec.source_file`.

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `heart_failure_clinical_records_dataset.csv` | `records` | UTF-8 CSV with a header; 299 source rows and 13 columns. Each row represents one patient. |

**Record identifiers and links.** No patient identifier is supplied. The generated `_record_id` identifies a row position within this table and package version; it does not identify a patient across releases. The dataset has one table and no table joins.

**Field interpretation.** The dictionary in `dataset.py` follows [UCI's variable descriptions](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records) and the [2020 study's Dataset section](https://pmc.ncbi.nlm.nih.gov/articles/PMC6998201/). Although UCI labels `age` as integer, the CSV contains `60.667`; the definition uses `number` to retain these fractional ages. The meaning of the follow-up fields is described above; unresolved measurement questions are listed below.

### Preparation and data notes

| Item | Details |
| --- | --- |
| **Upstream preparation** | The [2020 reanalysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6998201/) reports renaming fields from the original study. Preparation details affecting the repeated laboratory values remain unresolved below. |
| **This contribution** | `dataset.py` downloads the provider ZIP and uses `read_csv_table` to read the complete CSV with its header and comma delimiter. The shared builder applies the declared numeric types, retaining all rows, source columns, their order and numeric values. |
| **Checks and findings** | Full-file inspection finds no empty cells or `NA`, `NaN`, `null`, `None` or `?` markers, ignoring case. All source cells parse as numbers, and no two complete rows are identical. There are 96 deaths and 203 censored observations, with follow-up duration varying between patients. |

### Open questions

#### How were the repeated laboratory values produced?

CPK `582` occurs 47 times and platelets `263358.03` occurs 25 times. Serum creatinine `1.18` occurs in 11 censored records, and `1.83` in 8 records with death observed. These values occur in both S1 and UCI; their origin as measurements, replacements or rounding is undocumented. This affects how the recorded variation is interpreted. Original preparation notes or missingness indicators could clarify their origin.

#### When were measurements taken, and how was follow-up defined?

The start of `time` and the reasons for censoring are undocumented. Together with the absence of individual measurement dates noted above, this leaves the exact observation periods and measurement sequence unclear. A collection protocol could clarify these details.

#### How was high blood pressure defined?

The [2020 dataset description](https://pmc.ncbi.nlm.nih.gov/articles/PMC6998201/) states that the original study provides no diagnostic definition of high blood pressure. The threshold or rule behind a positive flag is therefore unclear; collection documentation or the study authors could clarify it.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records) publishes this copy under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the dataset and original study, retain attribution and identify modifications. |
| **Documentation** | The original paper, S1 release, UCI variable descriptions and 2020 reanalysis linked above; the latter's Dataset section and Tables 1–3 describe the fields. |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the shared tool as described in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset(
    "website/data-submissions/real-data/submissions/"
    "heart-failure-clinical-records-uci-519/dataset.py"
)
data = load_dataset(
    "heart-failure-clinical-records-uci-519", version="1.0.0"
)
records = data.table("records")
print(records.shape)
print(records[["age", "ejection_fraction", "serum_creatinine", "time", "DEATH_EVENT"]].head())
```

The loaded shape is `(299, 14)`: 13 source columns plus `_record_id`. The printed columns reproduce the preview above; `1.0.0` is the package version declared in `dataset.py`.
