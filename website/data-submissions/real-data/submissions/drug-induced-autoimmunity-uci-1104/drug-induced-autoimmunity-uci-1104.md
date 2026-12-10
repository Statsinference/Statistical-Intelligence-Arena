# Drug Induced Autoimmunity Prediction

## Dataset overview

The InterDIA study assembled drugs and autoimmunity labels from documented evidence and calculated molecular descriptors with RDKit. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `DIA_trainingset_RDKit_descriptors.csv` in file order, loaded as `development_drugs`. Shown columns are `Label`, `BalabanJ`, `BertzCT`, `Chi0`, `Chi0n`.

| Label | BalabanJ | BertzCT | Chi0 | Chi0n |
| --- | --- | --- | --- | --- |
| 0 | 1.821 | 1266.407 | 22.121 | 16.781 |
| 0 | 2.363 | 490.434 | 11.707 | 8.752 |
| 0 | 3.551 | 93.092 | 6.784 | 5.471 |
| 1 | 2.076 | 1053.003 | 21.836 | 16.995 |
| 1 | 2.888 | 549.823 | 14.629 | 9.746 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The InterDIA study assembled drugs and autoimmunity labels from documented evidence and calculated molecular descriptors with RDKit. See [Huang (2025), InterDIA](https://www.sciencedirect.com/science/article/pii/S0300483X25000204). [Publisher record](https://archive.ics.uci.edu/dataset/1104/drug_induced_autoimmunity_prediction). |
| **Source version and coverage** | UCI accession 1104 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/1104/drug_induced_autoimmunity_prediction) and [original download](https://archive.ics.uci.edu/static/public/1104/drug_induced_autoimmunity_prediction.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The deposit includes two RDKit tables and the descriptor dictionary `RDKit_ChemDes.xlsx`. [The authors’ study repository](https://github.com/Huangxiaojie2024/InterDIA#dataset) also supplies structures and descriptor views from other tools. |
| **People or units observed** | One curated drug with calculated descriptors and an autoimmunity label. |
| **Measurements and follow-up** | Each label is assigned at drug level. The measurements are calculated molecular descriptors. No patient exposures, event dates or time-at-risk are included. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `DIA_trainingset_RDKit_descriptors.csv` | `development_drugs` | 477 × 198. One curated drug with calculated descriptors and an autoimmunity label. |
| `source.zip` → `DIA_testset_RDKit_descriptors.csv` | `test_drugs` | 120 × 198. One curated drug with calculated descriptors and an autoimmunity label. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The authors report 118 DIA-positive and 359 DIA-negative development drugs, and 30 positive and 90 negative test drugs. In the CSVs these counts map to `1` and `0`, respectively, in both tables. The shipped counts are those before the model’s imbalance resampling. The public documentation used here does not specify a case-by-case evidence source or a complete negative-label adjudication rule.

**This contribution.** Reads the two deposited RDKit CSVs in file order. The companion descriptor dictionary documents the columns.

**Checks and findings.**

- **`development_drugs`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`test_drugs`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Huang (2025), InterDIA. UCI dataset DOI 10.24432/C5332M. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/1104/drug_induced_autoimmunity_prediction), [original study or data citation](https://www.sciencedirect.com/science/article/pii/S0300483X25000204). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/drug-induced-autoimmunity-uci-1104/dataset.py")
data = load_dataset("drug-induced-autoimmunity-uci-1104", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
