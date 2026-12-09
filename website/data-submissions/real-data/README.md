# Real datasets for statistical research

**One dataset per PR: one proposal (`.md`) and one ZIP of the original data (`.zip`).**

| Prepare | Location |
| --- | --- |
| **Proposal** — copy the [template](TEMPLATE.md) and fill its four sections | `website/data-submissions/real-data/submissions/<dataset-id>/<dataset-id>.md` |
| **Original data ZIP** — preserve the provider's filenames and file contents | `website/data-submissions/real-data/submissions/<dataset-id>/<dataset-id>.zip` |

Use one folder per dataset, with the same lowercase, hyphenated `<dataset-id>` for the folder and both files. Link the ZIP from the proposal and list its member paths and file size.

Follow the [collection guide](../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md) for **content requirements, the local check command and step-by-step PR submission**. Use the [real-data PR template](../../../.github/PULL_REQUEST_TEMPLATE/real-data.md).

Examples: [heart-failure proposal](submissions/heart-failure-clinical-records-uci-519/heart-failure-clinical-records-uci-519.md) · [heart-failure ZIP](submissions/heart-failure-clinical-records-uci-519/heart-failure-clinical-records-uci-519.zip) · [PBC example](EXAMPLE.md) · [PBC ZIP](examples/mayo-pbc.zip).

Use tables for comparable facts and descriptive paragraphs for open questions. Record each fact once. Contact the maintainers before submitting data with restricted redistribution or a ZIP larger than 100 MiB.
