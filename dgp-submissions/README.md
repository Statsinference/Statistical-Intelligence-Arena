# Contribute data to StatArena

Choose the guide that fits your contribution. Each guide includes a template, a filled example and instructions for submitting a pull request.

| Contribution | What to submit |
|---|---|
| [Simulated DGP](docs/SIMULATED_DGP.md) | A data-generating process with a scientific motivation, a defined estimand, a verifiable reference value and enough detail to reproduce the simulation. |
| [Real dataset](docs/REAL_DATA_PROBLEM.md) | One dataset folder containing a proposal and a ZIP of the original data. Describe the source, coverage, collection design, fields and sharing terms. Contributions may include the contributor’s own data. |

## Submit a proposal

Choose one track and submit one contribution per PR to `main` in the StatArena repository. For a simulation, add one completed Markdown proposal. For real data, place `<dataset-id>.md` and `<dataset-id>.zip` together in `website/data-submissions/real-data/submissions/<dataset-id>/`. The track guides provide templates, examples and local checks.

For simulations, use the [Simulated DGP PR template](https://github.com/Statsinference/Statistical-Intelligence-Arena/blob/main/.github/PULL_REQUEST_TEMPLATE/simulated-dgp.md) to show the structural equations in the PR description. For causal inference domains, also include the DAG.
For real datasets, use the [Real-data PR template](../.github/PULL_REQUEST_TEMPLATE/real-data.md) to link the proposal and ZIP and complete the submission checklist.

Use the track template to describe your contribution. If a simulation is intended for official evaluation or the data have restricted access, arrange private review of the full materials with a maintainer. The worked examples illustrate the submission format.
