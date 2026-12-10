# Heart-failure dataset example

This example uses UCI's Heart Failure Clinical Records dataset. Its two maintained files share one dataset folder:

| File | Read it for |
| --- | --- |
| [Proposal](submissions/heart-failure-clinical-records-uci-519/heart-failure-clinical-records-uci-519.md) | Collection evidence, source coverage, field interpretation and data issues. |
| [dataset.py](submissions/heart-failure-clinical-records-uci-519/dataset.py) | The source URL, field definitions and local-file reader. |

## How the source maps to a table

The definition downloads one ZIP from UCI and reads its CSV into the `records` table:

| Definition field | Value in this example |
| --- | --- |
| `Download.name` and `TableSpec.source_file` | `source.zip` |
| `TableSpec.archive_member` | `heart_failure_clinical_records_dataset.csv` |
| `TableSpec.name` | `records` |

The CSV contains **299 records and 13 source columns**. The builder retains their order and adds `_record_id`, a record position within the table and package version, not a patient identifier.

## Build, check and load

Install the shared tool using the [collection guide](../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool), then run this Python example from the **repository root** in that environment:

```python
from real_data import build_dataset, check_package, load_dataset

package = build_dataset(
    "website/data-submissions/real-data/submissions/"
    "heart-failure-clinical-records-uci-519/dataset.py"
)
check_package(package.path)

data = load_dataset("heart-failure-clinical-records-uci-519", version="1.0.0")
records = data.table("records")
print(records.shape)
print(records[["age", "ejection_fraction", "serum_creatinine", "time", "DEATH_EVENT"]].head())
```

The expected shape is **`(299, 14)`**: 13 source columns plus `_record_id`. The preview uses the same five columns as the proposal. Here, `1.0.0` is the package version declared in `dataset.py`.

Review the generated `report.md` and compare the preview with the proposal. Original downloads stay in `raw-cache/` and generated packages in `data-warehouse/`, both under `website/data-submissions/real-data/` and ignored by Git. The contribution consists of the two maintained files linked above.

For your own contribution, start with the [proposal template](TEMPLATE.md) and [Python template](DATASET_TEMPLATE.py), then follow the [collection guide](../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md).
