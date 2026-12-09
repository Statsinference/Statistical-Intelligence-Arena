# Contribute data to StatArena

Propose one simulated design or one real dataset per pull request. Use the appropriate track guide to describe the contribution.

| Track | What to propose | Start here |
| --- | --- | --- |
| Simulated DGP | A data-generating process with a statistical target and a reproducible reference value | [Guide](simulated-dgp/README.md) · [Template](simulated-dgp/TEMPLATE.md) · [JASA example](simulated-dgp/EXAMPLE.md) · [PR template](../../.github/PULL_REQUEST_TEMPLATE/simulated-dgp.md) |
| Real dataset | A ZIP of original data with a proposal describing their source, contents and use | [Guide](real-data/README.md) · [Template](real-data/TEMPLATE.md) · [PBC example](real-data/EXAMPLE.md) |

## Open a pull request

1. Create a branch from `main` in your fork of the [StatArena repository](https://github.com/Statsinference/Statistical-Intelligence-Arena). If you have write access, you can create the branch in StatArena directly.
2. Copy your track's template and keep its headings. For a simulation, save it as `website/data-submissions/simulated-dgp/submissions/<dataset-id>.md`. For real data, create `website/data-submissions/real-data/submissions/<dataset-id>/` and save `<dataset-id>.md` inside. Use a lowercase, hyphenated dataset ID.
3. For a simulated DGP, commit the single case file. For a real dataset, place `<dataset-id>.zip` beside the proposal in its dataset folder. Follow the [real-data submission steps](../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#3-check-and-submit) to check both files. [Open a pull request](https://github.com/Statsinference/Statistical-Intelligence-Arena/compare) with `main` as the base and your branch as the compare branch. Use the [Simulated DGP PR template](../../.github/PULL_REQUEST_TEMPLATE/simulated-dgp.md) for an equation preview and, for causal inference domains, a DAG, or the [Real-data PR template](../../.github/PULL_REQUEST_TEMPLATE/real-data.md) to describe the dataset and its sharing arrangement.
4. Check the **Website data contribution precheck** result and address any requested revisions in the same PR. A maintainer will assign a reviewer.

## Materials and access

For real datasets, submit the proposal and its original-data ZIP together. The proposal links the included copy and describes its origin, contents, reading instructions and use conditions. Arrange delivery or access for non-public data with the maintainers. See the [real-data guide](../../dgp-submissions/docs/REAL_DATA_PROBLEM.md) for file layout and large-file handling.

For simulations, arrange review of protected evaluation generators, exact parameters, seeds and case-specific truths through the agreed channel.

## Review

The automated check verifies the submission path and required sections. Simulated submissions contain one Markdown file; new real-data submissions contain one dataset folder under `submissions/`, with a Markdown proposal and ZIP matching the folder's name. For simulations, a reviewer examines the design, reference values and reproducibility. For real datasets, a reviewer considers the research value, collection description, contents and sharing arrangement before a maintainer decides whether to merge. A merged proposal records the contribution for the community. [Reviewer checklist](REVIEWING.md)
