# Sepsis Survival Minimal Clinical Records

## Dataset overview

The published files contain hospital admission records from Norway in 2011–2012 and a small South Korean external cohort. The admissions support analysis of hospital survival and of differences between the released cohorts. This contribution packages the released tables.

### Data preview (first five rows)

First five source records from `s41598-020-73558-3_sepsis_survival_dataset.zip → s41598-020-73558-3_sepsis_survival_primary_cohort.csv` in file order, loaded as `primary_cohort`. Shown columns are `age_years`, `sex_0male_1female`, `episode_number`, `hospital_outcome_1alive_0dead`.

| age_years | sex_0male_1female | episode_number | hospital_outcome_1alive_0dead |
| --- | --- | --- | --- |
| 21 | 1 | 1 | 1 |
| 20 | 1 | 1 | 1 |
| 21 | 1 | 1 | 1 |
| 77 | 0 | 1 | 1 |
| 72 | 0 | 1 | 1 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The published files contain hospital admission records from Norway in 2011–2012 and a small South Korean external cohort. See [Chicco and Jurman (2020), Survival prediction of patients with sepsis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7555553/). [Publisher record](https://archive.ics.uci.edu/dataset/827/sepsis+survival+minimal+clinical+records). |
| **Source version and coverage** | UCI accession 827 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/827/sepsis+survival+minimal+clinical+records) and [original download](https://archive.ics.uci.edu/static/public/827/sepsis+survival+minimal+clinical+records.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The Norwegian study cohort is contained in the primary cohort. The South Korean cohort is a separate external source. |
| **People or units observed** | One hospital admission in the named sepsis cohort. |
| **Measurements and follow-up** | The paper’s Table 1 describes the number of septic episodes experienced by the patient. All three files start at `episode_number=1`. In the Norwegian primary file the 84,811 rows at 1 equal the paper’s number of distinct subjects, supporting an ordinal episode interpretation. The UCI variable table calls this a count of prior episodes. The package retains the one-based numbers. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `s41598-020-73558-3_sepsis_survival_dataset.zip` → `s41598-020-73558-3_sepsis_survival_primary_cohort.csv` | `primary_cohort` | 110,204 × 4. One hospital admission in the named sepsis cohort. |
| `source.zip` → `s41598-020-73558-3_sepsis_survival_dataset.zip` → `s41598-020-73558-3_sepsis_survival_study_cohort.csv` | `study_cohort` | 19,051 × 4. One hospital admission in the named sepsis cohort. |
| `source.zip` → `s41598-020-73558-3_sepsis_survival_dataset.zip` → `s41598-020-73558-3_sepsis_survival_validation_cohort.csv` | `validation_cohort` | 137 × 4. One hospital admission in the named sepsis cohort. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The Norwegian study cohort applies Sepsis-3 to a subset of primary admissions. The outcome records hospital survival. The 9.351 days reported in the paper is the mean hospital stay of the primary cohort. There are no patient IDs or individual stay durations in the deposited tables.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`primary_cohort`** has 0 missing cells and 108,693 repeated full rows after applying the declared types and missing markers.
- **`study_cohort`** has 0 missing cells and 17,861 repeated full row after applying the declared types and missing markers.
- **`validation_cohort`** has 0 missing cells and 33 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Chicco and Jurman (2020), Survival prediction of patients with sepsis. UCI dataset DOI 10.24432/C53C8N. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/827/sepsis+survival+minimal+clinical+records), [original study or data citation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7555553/). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/sepsis-survival-minimal-clinical-records-uci-827/dataset.py")
data = load_dataset("sepsis-survival-minimal-clinical-records-uci-827", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
