# Heart Failure Clinical Records — Faisalabad Cohort

## Dataset overview

Records of 299 patients with heart failure treated in Faisalabad, Pakistan, combining clinical measurements, follow-up duration and death status. The data support research on clinical associations and survival distributions. This contribution supplies the complete UCI CSV and its source documentation.

### Data preview (first five rows)

First five records of `heart_failure_clinical_records_dataset.csv` in file order. Five of the 13 columns are shown, preserving the original names and values.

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
| Original collection | Ahmad, Munir, Bhatti, Aftab and Raza studied patients admitted to the Faisalabad Institute of Cardiology and Allied Hospital in Faisalabad, Pakistan, during April–December 2015. Their study was published in 2017. These collection details come from the [original paper's Abstract and Methods](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0181001). |
| Supplied version and coverage | UCI dataset 519, DOI `10.24432/C5Z89R`, downloaded on 2026-12-07. The [provider ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip) supplies one CSV; all its rows, columns and recorded follow-up endpoints are included. No file or subset from this release was omitted. |
| Related data | The 2017 paper's [S1 Data](https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0181001.s001) is an earlier copy of this cohort. Comparing the complete files confirms equal numeric records after the field mapping below, with different column and row order. The ZIP supplies the UCI copy. No separate entry for this cohort was found in the real-data submissions. |
| People observed | The original study describes patients with left ventricular systolic dysfunction in NYHA classes III or IV. It does not specify recruitment sequence or sampling fractions. The CSV contains no hospital identifier or sampling weights. |
| Measurements and follow-up | The [study](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0181001) describes the clinical characteristics as baseline. Blood reports supplied laboratory measurements; physicians' notes supplied `smoking` and `high_blood_pressure`. Individual measurement dates are absent. `time` records 4–285 days of follow-up and is read with `DEATH_EVENT`: 1 for death and 0 for censoring. The exact start of follow-up and censoring reasons are undocumented. |

## Data contents

### Files

**ZIP download:** [Download original data](heart-failure-clinical-records-uci-519.zip).

| Data file inside ZIP | Contents |
| --- | --- |
| `heart_failure_clinical_records_dataset.csv` | UTF-8 CSV with a header; 299 records and 13 columns. Each row represents one patient. |

**Record identifiers and links.** No patient identifier is supplied. Row position locates a record within this copy; the dataset contains one table.

**ZIP size:** 3,905 bytes.

### Field dictionary

Definitions and units follow [UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records) and the [study documentation](https://pmc.ncbi.nlm.nih.gov/articles/PMC6998201/). The original S1 column names are included to make the relationship between the two copies readable.

| Field | Meaning and units | Values or notes |
| --- | --- | --- |
| `age` | Age, years | Includes fractional values of `60.667`. S1: `Age`. |
| `anaemia` | Anaemia: 1 yes, 0 no | The study used haematocrit below 36%. S1: `Anaemia`. |
| `creatinine_phosphokinase` | Blood CPK; provider unit mcg/L | S1: `CPK`. |
| `diabetes` | Diabetes: 1 yes, 0 no | S1: `Diabetes`. |
| `ejection_fraction` | Ejection fraction, percent | S1: `Ejection.Fraction`. |
| `high_blood_pressure` | Hypertension: 1 yes, 0 no | Diagnostic threshold is unspecified. S1: `BP`. |
| `platelets` | Platelets; provider unit kiloplatelets/mL | S1: `Pletelets` (original spelling). |
| `serum_creatinine` | Serum creatinine, mg/dL | S1: `Creatinine`. |
| `serum_sodium` | Serum sodium, mEq/L | S1: `Sodium`. |
| `sex` | Recorded sex: 0 woman, 1 man | S1: `Gender`. |
| `smoking` | Smoking: 1 yes, 0 no | S1: `Smoking`. |
| `time` | Observed follow-up duration, days | Read with `DEATH_EVENT`. S1: `TIME`. |
| `DEATH_EVENT` | 1 death observed; 0 censored | Status at the end of the recorded follow-up. S1: `Event`. |

### Preparation and data notes

| Item | Details |
| --- | --- |
| Upstream preparation | The [2020 reanalysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6998201/) reports renaming fields from the original study. Handling of missing or rounded laboratory values before release is undocumented. |
| This contribution | Repacked the CSV from the UCI download into the supplied ZIP with compression. The CSV bytes, values, column names and row order are unchanged. |
| Missingness and identifiers | The complete file has no empty cells or `NA`, `NaN`, `null`, `None` or `?` markers, ignoring case. All cells parse as numbers, and no two complete rows are identical. |
| Endpoint counts | 96 deaths and 203 censored observations. The observation window varies between patients. |

### Open questions

#### How were the repeated laboratory values produced?

CPK `582` occurs 47 times and platelets `263358.03` occurs 25 times. Serum creatinine `1.18` occurs in 11 censored records, and `1.83` in 8 records with death observed. These values occur in both S1 and UCI; their origin as measurements, replacements or rounding is undocumented.

The original preparation notes and missingness indicators would establish how to interpret these values. They would need to be obtained from the study authors.

#### When were measurements taken, and how was follow-up defined?

The paper calls the clinical characteristics baseline, but the files supply no measurement dates, follow-up start dates or censoring reasons. These details determine the order of measurements and the period each patient was observed.

The collection protocol could clarify the start of follow-up, measurement timing and handling of patients lost to follow-up.

#### How was high blood pressure defined?

The original study refers to physicians' notes. The 2020 dataset description states that the diagnostic definition is missing. The collection documentation or study authors could provide the threshold or rule used to assign this field.

## Sharing and available materials

| Item | Details |
| --- | --- |
| Use and redistribution | [UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records) publishes this copy under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the dataset and original study, retain attribution and identify modifications. |
| Documentation | The original paper and S1 release linked above; [Chicco and Jurman (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6998201/), especially the Dataset section and Tables 1–3; UCI variable descriptions. |

### How to read the included data

Run from the repository root with Python 3; only the standard library is needed. The CSV uses UTF-8, a comma delimiter and a header. This reader preserves all records and source values as strings; retain fractional ages when converting numeric fields.

```python
import csv
from io import TextIOWrapper
from zipfile import ZipFile

archive_path = (
    "website/data-submissions/real-data/submissions/"
    "heart-failure-clinical-records-uci-519/"
    "heart-failure-clinical-records-uci-519.zip"
)
with ZipFile(archive_path) as archive:
    with archive.open("heart_failure_clinical_records_dataset.csv") as member:
        stream = TextIOWrapper(member, encoding="utf-8", newline="")
        rows = list(csv.DictReader(stream))
```
