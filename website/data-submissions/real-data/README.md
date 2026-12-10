# Real datasets for statistical research

**Submit one dataset per PR: one Markdown proposal and one `dataset.py`, in the same dataset folder.**

```text
website/data-submissions/real-data/submissions/<dataset-id>/
├── <dataset-id>.md
└── dataset.py
```

| Prepare | Starting point | Contents |
| --- | --- | --- |
| **Proposal** | [Markdown template](TEMPLATE.md) | Collection context, source evidence, table relationships, data issues and sharing terms. |
| **Source definition** | [Python template](DATASET_TEMPLATE.py) | Source URLs, package version, table schemas and the local-file reader. |

Choose an ID using lowercase letters, digits and hyphens. The folder name, proposal filename and `DATASET.dataset_id` must match.

Follow the [collection guide](../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md) to inspect the source, complete both files, and build, check and load the package locally. Then open one PR for the dataset using the [PR template](../../../.github/PULL_REQUEST_TEMPLATE/real-data.md).

**Worked example:** [Heart-failure walkthrough](EXAMPLE.md), including the completed proposal, definition and expected output.

**Submit the two source files.** The shared tool downloads originals into `raw-cache/` and builds packages in `data-warehouse/`, both under this directory and ignored by Git. See the [tool reference](real_data/README.md) for APIs, caching and package versions.
