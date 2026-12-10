# Parkinsons

## Dataset overview

The Oxford voice-measurement study collected sustained phonations from participants with Parkinson’s disease and healthy controls. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `parkinsons.data` in file order, loaded as `voice_recordings`. Shown columns are `name`, `MDVP:Fo(Hz)`, `MDVP:Fhi(Hz)`, `MDVP:Flo(Hz)`, `MDVP:Jitter(%)`.

| name | MDVP:Fo(Hz) | MDVP:Fhi(Hz) | MDVP:Flo(Hz) | MDVP:Jitter(%) |
| --- | --- | --- | --- | --- |
| phon_R01_S01_1 | 119.99200 | 157.30200 | 74.99700 | 0.00784 |
| phon_R01_S01_2 | 122.40000 | 148.65000 | 113.81900 | 0.00968 |
| phon_R01_S01_3 | 116.68200 | 131.11100 | 111.55500 | 0.01050 |
| phon_R01_S01_4 | 116.67600 | 137.87100 | 111.36600 | 0.00997 |
| phon_R01_S01_5 | 116.01400 | 141.78100 | 110.65500 | 0.01284 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The Oxford voice-measurement study collected sustained phonations from participants with Parkinson’s disease and healthy controls. See [Little et al. (2009), Suitability of dysphonia measurements for telemonitoring of Parkinson’s disease](https://doi.org/10.1109/TBME.2008.2005954). [Publisher record](https://archive.ics.uci.edu/dataset/174/parkinsons). |
| **Source version and coverage** | UCI accession 174 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/174/parkinsons) and [original download](https://archive.ics.uci.edu/static/public/174/parkinsons.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | [Parkinsons Telemonitoring](../parkinsons-telemonitoring-uci-189/parkinsons-telemonitoring-uci-189.md) provides a separate longitudinal recording study. The UCI 174 ZIP also contains a copy of its files. |
| **People or units observed** | One sustained-vowel recording from a study participant. |
| **Measurements and follow-up** | Each row is one voice recording. The source reports 31 people. Removing the last recording token from `name` yields 32 distinct prefixes in this file. This difference remains unresolved against a subject lookup, so the package retains the source recording names. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `parkinsons.data` | `voice_recordings` | 195 × 24. One sustained-vowel recording from a study participant. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The provider derives acoustic measurements from voice recordings, including frequency, jitter, shimmer, noise ratios and nonlinear measures. The ZIP also contains files belonging to the separate telemonitoring release. This package uses `parkinsons.data`.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`voice_recordings`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Little et al. (2009), Suitability of dysphonia measurements for telemonitoring of Parkinson’s disease. UCI dataset DOI 10.24432/C59C74. |
| **Documentation** | [UCI release and archived `parkinsons.names`](https://archive.ics.uci.edu/dataset/174/parkinsons) · [Little et al., recording study](https://doi.org/10.1109/TBME.2008.2005954). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/parkinsons-uci-174/dataset.py")
data = load_dataset("parkinsons-uci-174", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
