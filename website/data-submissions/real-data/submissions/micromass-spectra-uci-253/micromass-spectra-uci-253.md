# MicroMass

## Dataset overview

The authors measured mass spectra for individual microbial strains and prepared physical mixtures of strains. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `micromass_un_anonymized.zip → micromass/pure_spectra_matrix.csv` in file order, loaded as `pure_spectra`. Shown columns are `bin_1`, `bin_2`, `bin_3`, `bin_4`, `bin_5`.

| bin_1 | bin_2 | bin_3 | bin_4 | bin_5 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The authors measured mass spectra for individual microbial strains and prepared physical mixtures of strains. See [Mahé et al. (2014), A large scale study of the mass spectrometry based identification of bacteria using MALDI-TOF](https://doi.org/10.1016/j.chemolab.2014.05.010). [Publisher record](https://archive.ics.uci.edu/dataset/253/micromass). |
| **Source version and coverage** | UCI accession 253 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/253/micromass) and [original download](https://archive.ics.uci.edu/static/public/253/micromass.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The pure and prepared mixture experiments each have an intensity file and companion metadata. The two named-species files are used here. |
| **People or units observed** | One measured spectrum, binned into ordered intensity features. |
| **Measurements and follow-up** | Each intensity matrix aligns by row with its corresponding species/strain metadata table. Repeated spectra and mixtures remain separate rows. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `micromass_un_anonymized.zip` → `micromass/pure_spectra_matrix.csv` | `pure_spectra` | 571 × 1300. One measured spectrum, binned into ordered intensity features. |
| `source.zip` → `micromass_un_anonymized.zip` → `micromass/pure_spectra_metadata_with-species-name.csv` | `pure_metadata` | 571 × 2. Metadata for one spectrum, aligned by file order with the corresponding intensity matrix. |
| `source.zip` → `micromass_un_anonymized.zip` → `micromass/mixed_spectra_matrix.csv` | `mixed_spectra` | 360 × 1300. One measured spectrum, binned into ordered intensity features. |
| `source.zip` → `micromass_un_anonymized.zip` → `micromass/mixed_spectra_metadata_with-species-names.csv` | `mixed_metadata` | 360 × 9. Metadata for one spectrum, aligned by file order with the corresponding intensity matrix. |

**Record identifiers and links.** Join `pure_spectra` to `pure_metadata` and `mixed_spectra` to `mixed_metadata` by their matching `_record_id` within each experiment. The pairwise matches are by published row position. The metadata repeat strain IDs across reference spectra. Within the mixture experiment, `Mixture_Label` identifies the species pair, `Mixture_Id` identifies a strain pair within it, and `Replicate` identifies the acquisition within a strain pair and `Ratio`. `Proportion` preserves the publisher’s numeric concentration field.

### Preparation and data notes

**Upstream preparation.** The VITEK-MS release represents each measured spectrum as a processed vector of 1,300 intensity values. The provider reports 571 spectra from 213 reference strains and 360 spectra in its physical mixture experiment. The named companion CSVs provide the same metadata with species names in place of anonymous codes, according to `micromass/README.txt`. The reference taxonomy is supplied separately as node–parent edges in named and coded text files and as graphics in the [original archive](https://archive.ics.uci.edu/static/public/253/micromass.zip). The four analysis tables use the named metadata. The archive supplies the alternate metadata and reference taxonomy. [Mixture study](https://pubmed.ncbi.nlm.nih.gov/24443381/)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`pure_spectra`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`pure_metadata`** has 0 missing cells and 358 repeated full rows after applying the declared types and missing markers.
- **`mixed_spectra`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`mixed_metadata`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Mahé et al. (2014), A large scale study of the mass spectrometry based identification of bacteria using MALDI-TOF. UCI dataset DOI 10.24432/C5T61S. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/253/micromass), [original study or data citation](https://doi.org/10.1016/j.chemolab.2014.05.010). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/micromass-spectra-uci-253/dataset.py")
data = load_dataset("micromass-spectra-uci-253", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
