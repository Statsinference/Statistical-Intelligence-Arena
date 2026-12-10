# Early Stage Diabetes Risk Prediction

## Dataset overview

Questionnaires were collected from patients at Sylhet Diabetes Hospital, Bangladesh, with clinician approval. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `diabetes_data_upload.csv` in file order, loaded as `records`. Shown columns are `Age`, `Gender`, `Polyuria`, `Polydipsia`, `sudden weight loss`.

| Age | Gender | Polyuria | Polydipsia | sudden weight loss |
| --- | --- | --- | --- | --- |
| 40 | Male | No | Yes | No |
| 58 | Male | No | No | No |
| 41 | Male | Yes | No | No |
| 45 | Male | No | No | Yes |
| 60 | Male | Yes | Yes | Yes |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | Questionnaires were collected from patients at Sylhet Diabetes Hospital, Bangladesh, with clinician approval. [Publisher record](https://archive.ics.uci.edu/dataset/529/early+stage+diabetes+risk+prediction+dataset). |
| **Source version and coverage** | UCI accession 529 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/529/early+stage+diabetes+risk+prediction+dataset) and [original download](https://archive.ics.uci.edu/static/public/529/early+stage+diabetes+risk+prediction+dataset.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One patient questionnaire with a diabetes class. |
| **Measurements and follow-up** | Each row represents one source questionnaire. The release encodes symptom presence and a diabetes classification. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `diabetes_data_upload.csv` | `records` | 520 × 17. One patient questionnaire with a diabetes class. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The authors describe questionnaires from recently diabetic patients and nondiabetic patients with some symptoms. Their preprocessing excluded incomplete questionnaires. The release labels the diabetes class `Positive` or `Negative`. The authors do not report the class confirmation protocol or the timing of diagnosis relative to the questionnaire. [Original study, section 5.1 and Table 2](https://doi.org/10.1007/978-981-13-8798-2_12).

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Field meanings.** The 14 `Yes`/`No` responses cover frequent or excessive urination, thirst, sudden weight loss, weakness, excessive hunger, genital thrush, blurred vision, itching, irritability, delayed healing, partial paresis, muscle stiffness, hair loss, and obesity. The source retains `Male` and `Female` in `Gender`.

**Checks and findings.** **`records`** has 0 missing cells and 269 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Islam, Ferdousi, Rahman and Bushra, Early Stage Diabetes Risk Prediction Dataset. UCI dataset DOI 10.24432/C5VG8H. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/529/early+stage+diabetes+risk+prediction+dataset), [Original study](https://doi.org/10.1007/978-981-13-8798-2_12). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/early-stage-diabetes-risk-prediction-uci-529/dataset.py")
data = load_dataset("early-stage-diabetes-risk-prediction-uci-529", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
