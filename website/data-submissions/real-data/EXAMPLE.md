# Mayo Clinic Primary Biliary Cirrhosis Data

## Dataset overview

Patient records from the Mayo Clinic PBC study combine a randomized-trial component, clinical measurements, follow-up endpoints and a non-trial group. This example supplies the complete UCI CSV, retaining both groups and the recorded missingness.

### Data preview (first five rows)

First five records of `cirrhosis.csv` in file order. Five of the 20 columns are shown, preserving original names and values.

| ID | Drug | N_Days | Status | Bilirubin |
| --- | --- | --- | --- | --- |
| 1 | D-penicillamine | 400 | D | 14.5 |
| 2 | D-penicillamine | 4500 | C | 1.1 |
| 3 | D-penicillamine | 1012 | D | 1.4 |
| 4 | D-penicillamine | 1925 | D | 1.8 |
| 5 | Placebo | 1504 | CL | 3.4 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| Original collection | The Mayo Clinic PBC study ran during 1974–1984, as described by [UCI](https://archive.ics.uci.edu/dataset/878/cirrhosis+patient+survival+prediction+dataset-1) and the [R study documentation](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html). UCI cites [Dickson et al. (1989)](https://pubmed.ncbi.nlm.nih.gov/2737595/), “Prognosis in primary biliary cirrhosis: model for decision making.” |
| Supplied version and coverage | UCI dataset 878, DOI `10.24432/C5R02G`, downloaded on 2026-12-07. The [provider release](https://archive.ics.uci.edu/static/public/878/cirrhosis+patient+survival+prediction+dataset-1.zip) supplies one patient-level table, `cirrhosis.csv`; all its rows, columns and recorded follow-up endpoints are included. No file or subset from this release was omitted. |
| Related data | The repository's [Mayo PBC one-year analysis](submissions/pbc-mayo-penicillamine-one-year-ate.md) uses the trial subset of the same UCI source. This example retains the full table. The [R PBC copy](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html) covers the same study with different units and codes; its row-level correspondence remains an open question below. |
| People observed | [UCI's collection description](https://archive.ics.uci.edu/dataset/878/cirrhosis+patient+survival+prediction+dataset-1) identifies the first 312 records as randomized-trial participants and the remaining 106 as non-trial participants. In the supplied CSV, the first group has `ID` 1–312 and `Drug` equal to `D-penicillamine` or `Placebo`; the second has `ID` 313–418 and `Drug=NA`. These record and treatment patterns were checked in the file. |
| Measurements and follow-up | `N_Days` and `Status` jointly record follow-up duration and endpoint. The [UCI codebook](https://archive.ics.uci.edu/dataset/878/cirrhosis+patient+survival+prediction+dataset-1) defines the observation period as registration to death, transplantation or study analysis in July 1986, whichever came first. Individual clinical measurement dates are absent; their timing needs confirmation from the collection documentation. |

## Data contents

### Files

**ZIP download:** [Download original data](examples/mayo-pbc.zip).

| Data file inside ZIP | Contents |
| --- | --- |
| `cirrhosis.csv` | CSV with a header; 418 records and 20 columns. Each row represents one patient. |

**Record identifiers and links.** `ID` is complete and unique; the dataset contains one table.

**ZIP size:** 11,000 bytes.

### Field dictionary

Definitions and units are given in the [UCI codebook](https://archive.ics.uci.edu/dataset/878/cirrhosis+patient+survival+prediction+dataset-1). The file uses literal `NA` for missing values. Follow-up fields describe the observation endpoint; the exact timing of individual clinical measurements remains to be confirmed.

| Field | Meaning and units | Values or notes |
| --- | --- | --- |
| `ID` | Patient record identifier | Complete and unique in this file. |
| `Drug` | Recorded study treatment | D-penicillamine or Placebo; `NA` marks the non-trial records described above. |
| `N_Days` | Days from registration to the recorded endpoint | Read with `Status`. |
| `Status` | Follow-up endpoint | C: censored; CL: censored due to transplantation; D: death. |
| `Age`, `Sex` | Age in days; recorded sex | Sex uses F/M. |
| `Ascites`, `Hepatomegaly`, `Spiders` | Clinical signs | N/Y, with NA for missing entries. |
| `Edema` | Edema and diuretic therapy | N: neither edema nor diuretic therapy; S: edema without diuretics or resolved by them; Y: edema despite diuretics. |
| Laboratory fields | `Bilirubin`, `Cholesterol`, `Albumin`, `Copper`, `Alk_Phos`, `SGOT`, `Tryglicerides`, `Platelets`, `Prothrombin` | Individual units are in the codebook. `Tryglicerides` preserves the CSV spelling. |
| `Stage` | Histologic stage | 1–4, with NA for missing entries. |

### Preparation and data notes

| Item | Details |
| --- | --- |
| Upstream preparation | The [UCI page](https://archive.ics.uci.edu/dataset/878/cirrhosis+patient+survival+prediction+dataset-1) describes filtering missing treatment, mean imputation and one-hot encoding. The included file retains missing values and text categories; the processing history needs clarification. |
| This contribution | Repacked the CSV from the UCI download into the supplied ZIP with compression. The CSV bytes, values, column names and row order are unchanged. |
| File checks | All records were read. Missingness ranges from 0 to 136 records per column; `Tryglicerides` has the most missing values. The file contains 158 D-penicillamine records, 154 Placebo records and 106 missing treatment entries; endpoint counts are 161 D, 232 C and 25 CL. |
| Related processed version | Data Foundry's [definition](https://github.com/TabArena/data-foundry/blob/114f8bf91b8c108d6fe6dca3a15fa29e0384bee2/datasets/_dev/tabarena-v0pt2/cirrhosis_patient_survival_prediction/dataset.py) and [curation record](https://github.com/TabArena/data-foundry/blob/114f8bf91b8c108d6fe6dca3a15fa29e0384bee2/curation/records/cirrhosis_patient_survival_prediction.md) describe sample selection and a five-year prediction outcome. |

### Open questions

#### Which file received the preprocessing described by UCI?

The provider describes filtering, imputation and encoding, while the offered CSV retains missing values and text categories. Linking the processing description to its output would clarify this copy's preparation history.

#### When were the clinical measurements taken?

The related Data Foundry definition describes registration measurements. Confirmation for each clinical field, including any exceptions, requires the original collection documentation. This would establish the order of measurements relative to follow-up.

#### How do the UCI and R copies differ?

UCI records age in days; R records it in years. Endpoint codes also differ. A comparison of IDs, units, values and missingness is needed to establish the exact correspondence between the copies.

## Sharing and available materials

| Item | Details |
| --- | --- |
| Use and redistribution | [UCI](https://archive.ics.uci.edu/dataset/878/cirrhosis+patient+survival+prediction+dataset-1) publishes this copy under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the source, retain attribution and identify modifications. |
| Documentation | UCI codebook, [R PBC documentation](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html), [Dickson et al. (1989)](https://pubmed.ncbi.nlm.nih.gov/2737595/) and the related processing records linked above. |

### How to read the included data

Run from the repository root with Python 3; only the standard library is needed. The CSV uses UTF-8, a comma delimiter and a header. The code reads all records, converting `NA` to `None` in memory and retaining other values as strings.

```python
import csv
from io import TextIOWrapper
from zipfile import ZipFile

archive_path = (
    "website/data-submissions/real-data/examples/"
    "mayo-pbc.zip"
)
with ZipFile(archive_path) as archive:
    with archive.open("cirrhosis.csv") as member:
        stream = TextIOWrapper(member, encoding="utf-8", newline="")
        rows = [
            {name: None if value == "NA" else value for name, value in row.items()}
            for row in csv.DictReader(stream)
        ]
```
