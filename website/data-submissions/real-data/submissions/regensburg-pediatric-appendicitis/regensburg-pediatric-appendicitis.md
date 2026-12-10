# Regensburg Pediatric Appendicitis Dataset

## Dataset overview

The retrospective cohort records pediatric admissions evaluated for suspected appendicitis at St. Hedwig Hospital, Regensburg, from 2016 to 2021. The clinical records support analysis of associations between ultrasound findings, examination results and observed management. This contribution packages the released tables.

### Data preview (first five rows)

First five source records from `app_data.xlsx (sheet 'All cases')` in file order, loaded as `cases`. Shown columns are `Age`, `BMI`, `Sex`, `Height`, `Weight`.

| Age | BMI | Sex | Height | Weight |
| --- | --- | --- | --- | --- |
| 12.68 | 16.9 | female | 148 | 37 |
| 14.1 | 31.9 | male | 147 | 69.5 |
| 14.14 | 23.3 | female | 163 | 62 |
| 16.37 | 20.6 | female | 165 | 56 |
| 11.08 | 16.9 | female | 163 | 45 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The retrospective cohort records pediatric admissions evaluated for suspected appendicitis at St. Hedwig Hospital, Regensburg, from 2016 to 2021. See [Marcinkevičs et al. (2023), Regensburg Pediatric Appendicitis Dataset](https://doi.org/10.5281/zenodo.7711412). [Publisher record](https://doi.org/10.5281/zenodo.7711412). |
| **Source version and coverage** | The authors’ Zenodo deposit 7711412, version 1.03. See the [release page](https://doi.org/10.5281/zenodo.7711412) and [original download](https://zenodo.org/api/records/7711412/files/app_data.xlsx/content). The package reads `app_data.xlsx`. |
| **Related data** | The companion `US_Pictures.zip` archive contains the source B-mode images. The [publisher README](https://zenodo.org/api/records/7711412/files/README.md/content) documents the filename pattern: `US_Number` matches the subject part and multiple views can share it. |
| **People or units observed** | One pediatric admission assessed for suspected appendicitis. |
| **Measurements and follow-up** | The workbook’s `Data Summary` sheet documents timing and units. Admission exams, labs and ultrasound may be recorded at different stages. The preliminary diagnosis is the clinician’s suspicion. Management and severity may reflect follow-up, and length of stay is known at discharge. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `app_data.xlsx` (sheet 'All cases') | `cases` | 782 × 58. One pediatric admission assessed for suspected appendicitis. |

**Record identifiers and links.** The package adds a one-based `_record_id` within the table. `US_Number` links to the companion image subject and is recorded for 760 cases, all distinct in the supplied sheet. No image is needed to build the table.

### Preparation and data notes

**Upstream preparation.** The workbook documents histological confirmation for operated patients. For conservative management, the label uses an appendix diameter of at least 6 mm together with an Alvarado or Pediatric Appendicitis Score of at least 4. These measurements can therefore be part of the definition of `Diagnosis`. The observed `simultaneous appendectomy` category is retained alongside the three management levels listed in the workbook dictionary.

**This contribution.** Reads the 58 populated columns of `All cases` as deposited. The 11 empty trailing layout columns, the documentation sheet, and the companion image archive and split helper are outside the table.

**Checks and findings.** **`cases`** has 14,008 missing cells (including `Abscess_Location` 769, `Gynecological_Findings` 756, `Conglomerate_of_Bowel_Loops` 739) and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) per the provider. Cite Marcinkevičs et al. (2023), Regensburg Pediatric Appendicitis Dataset. The data license limits use of the material to noncommercial purposes and requires attribution. |
| **Documentation** | [Zenodo release](https://doi.org/10.5281/zenodo.7711412) · [Workbook, `Data Summary` sheet](https://zenodo.org/api/records/7711412/files/app_data.xlsx/content) · [Publisher README](https://zenodo.org/api/records/7711412/files/README.md/content). |
| **Reader dependencies** | In addition to `real_data`, install `openpyxl`. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```text
python -m pip install openpyxl
```

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/regensburg-pediatric-appendicitis/dataset.py")
data = load_dataset("regensburg-pediatric-appendicitis", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
