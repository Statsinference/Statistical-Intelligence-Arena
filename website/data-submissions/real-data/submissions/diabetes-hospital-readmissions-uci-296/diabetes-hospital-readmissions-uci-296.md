# Diabetes 130-US Hospitals for Years 1999-2008

## Dataset overview

The release extracts qualifying inpatient encounters for people with diabetes at 130 US hospitals and integrated delivery networks during 1999–2008. The encounter records support analysis of repeat hospitalizations, missing measurements and readmission patterns. This contribution packages the released tables.

### Data preview (first five rows)

First five source records from `diabetic_data.csv` in file order, loaded as `encounters`. Shown columns are `encounter_id`, `patient_nbr`, `race`, `gender`, `age`.

| encounter_id | patient_nbr | race | gender | age |
| --- | --- | --- | --- | --- |
| 2278392 | 8222157 | Caucasian | Female | [0-10) |
| 149190 | 55629189 | Caucasian | Female | [10-20) |
| 64410 | 86047875 | AfricanAmerican | Female | [20-30) |
| 500364 | 82442376 | Caucasian | Male | [30-40) |
| 16680 | 42519267 | Caucasian | Male | [40-50) |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The release extracts qualifying inpatient encounters for people with diabetes at 130 US hospitals and integrated delivery networks during 1999–2008. See [Strack et al. (2014), Impact of HbA1c Measurement on Hospital Readmission Rates](https://doi.org/10.1155/2014/781670). [Publisher record](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008). |
| **Source version and coverage** | UCI accession 296 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008) and [original download](https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | Three codebook blocks document the categories used in the encounter table. |
| **People or units observed** | One qualifying inpatient encounter. |
| **Measurements and follow-up** | encounter_id identifies a stay and patient_nbr allows repeated stays to be grouped. Admission, discharge and referral codes have separate dictionaries. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `diabetic_data.csv` | `encounters` | 101,766 × 50. One qualifying inpatient encounter. |
| `source.zip` → `IDS_mapping.csv` (block `admission_type_id`) | `admission_type_codes` | 8 × 2. One published code and its description. |
| `source.zip` → `IDS_mapping.csv` (block `discharge_disposition_id`) | `discharge_disposition_codes` | 30 × 2. One published code and its description. |
| `source.zip` → `IDS_mapping.csv` (block `admission_source_id`) | `admission_source_codes` | 25 × 2. One published code and its description. |

**Record identifiers and links.** Connect `encounters` to `admission_type_codes` by `admission_type_id`, to `discharge_disposition_codes` by `discharge_disposition_id`, and to `admission_source_codes` by `admission_source_id`. All observed encounter codes have a matching row in their respective published mappings. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The release includes inpatient encounters with a diabetes diagnosis, a stay of 1–14 days, laboratory testing, and medication administration. `readmitted` records the first inpatient readmission found after discharge. UCI defines `<30` as less than 30 days, `>30` as more than 30 days, and `NO` as no record of readmission. The released codebook does not specify exactly 30 days. The paper uses a binary outcome for its analysis. [Strack et al., section 2 and Table 1](https://doi.org/10.1155/2014/781670).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Medication and measurement codes.** Each drug field uses `No` for no prescription, `Steady` for unchanged dosage, and `Up` or `Down` for a dose increase or decrease during the stay. `change` uses `Ch` and `No` for any recorded dosage or generic-drug change and its absence. `diabetesMed` uses `Yes` or `No` for whether a diabetes medication was prescribed. `None` in `max_glu_serum` and `A1Cresult` means the test was not measured.

**Checks and findings.**

- **`encounters`** has 192,849 missing cells (including `weight` 98,569, `medical_specialty` 49,949, `payer_code` 40,256) and 0 repeated full rows after applying the declared types and missing markers.
- **`admission_type_codes`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`discharge_disposition_codes`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`admission_source_codes`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Strack et al. (2014), Impact of HbA1c Measurement on Hospital Readmission Rates. UCI dataset DOI 10.24432/C5230J. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008), [original study or data citation](https://doi.org/10.1155/2014/781670). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/diabetes-hospital-readmissions-uci-296/dataset.py")
data = load_dataset("diabetes-hospital-readmissions-uci-296", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
