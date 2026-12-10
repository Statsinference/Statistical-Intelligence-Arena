# Concrete Compressive Strength

## Dataset overview

I-Cheng Yeh compiled laboratory concrete strength measurements across mixtures and curing ages. This contribution provides a reproducible copy of the source tables.

### Data preview (first five rows)

First five source records from `Concrete_Data.xls (sheet 'Sheet1')` in file order, loaded as `records`. Shown columns are `Cement (component 1)(kg in a m^3 mixture)`, `Blast Furnace Slag (component 2)(kg in a m^3 mixture)`, `Fly Ash (component 3)(kg in a m^3 mixture)`, `Water  (component 4)(kg in a m^3 mixture)`, `Superplasticizer (component 5)(kg in a m^3 mixture)`.

| Cement (component 1)(kg in a m^3 mixture) | Blast Furnace Slag (component 2)(kg in a m^3 mixture) | Fly Ash (component 3)(kg in a m^3 mixture) | Water  (component 4)(kg in a m^3 mixture) | Superplasticizer (component 5)(kg in a m^3 mixture) |
| --- | --- | --- | --- | --- |
| 540 | 0 | 0 | 162 | 2.5 |
| 540 | 0 | 0 | 162 | 2.5 |
| 332.5 | 142.5 | 0 | 228 | 0 |
| 332.5 | 142.5 | 0 | 228 | 0 |
| 198.6 | 132.4 | 0 | 192 | 0 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | I-Cheng Yeh compiled laboratory concrete strength measurements across mixtures and curing ages. See [Yeh (1998), Modeling of strength of high-performance concrete using artificial neural networks](https://doi.org/10.1016/S0008-8846(98)00165-3). [Publisher record](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength). |
| **Source version and coverage** | UCI accession 165 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength) and [original download](https://archive.ics.uci.edu/static/public/165/concrete+compressive+strength.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | No overlap with another submission was identified from the source documentation. |
| **People or units observed** | One concrete mixture and curing age with a measured strength. |
| **Measurements and follow-up** | Mixture masses and age are measured at specimen level in the workbook. Batch identifiers and an assignment scheme are not supplied. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `Concrete_Data.xls` (sheet 'Sheet1') | `records` | 1,030 × 9. One concrete mixture and curing age with a measured strength. |

**Record identifiers and links.** The source grouping and keys are described above. The package adds a one-based `_record_id` within each table.

### Preparation and data notes

**Upstream preparation.** The strength column is a measured response. Repeated mixtures and ages are retained.

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.** **`records`** has 0 missing cells and 25 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Yeh (1998), Modeling of strength of high-performance concrete using artificial neural networks. UCI dataset DOI 10.24432/C5PK67. Retain attribution to I-Cheng Yeh and the copyright notice supplied in `Concrete_Readme.txt`. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength), [original study or data citation](https://doi.org/10.1016/S0008-8846(98)00165-3). |
| **Reader dependencies** | In addition to `real_data`, install `python-calamine`. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```text
python -m pip install python-calamine
```

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/concrete-compressive-strength-uci-165/dataset.py")
data = load_dataset("concrete-compressive-strength-uci-165", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
