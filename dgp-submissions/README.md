# Contribute data to StatArena

Choose a track below. Its guide links the required templates, a worked example and submission steps.

| Contribution | What to submit |
|---|---|
| [Simulated DGP](docs/SIMULATED_DGP.md) | A data-generating process with a scientific motivation, a defined estimand, a verifiable reference value and enough detail to reproduce the simulation. |
| [Real dataset](docs/REAL_DATA_PROBLEM.md) | One dataset folder with a Markdown proposal documenting the source and collection, plus `dataset.py` for downloading and reading the data. |

## Submit a proposal

**Submit one contribution per PR to `main`.** For a simulation, add one completed Markdown proposal. For real data, place `<dataset-id>.md` and `dataset.py` together in `website/data-submissions/real-data/submissions/<dataset-id>/`, then build, check and load the package locally using the guide.

For simulations, use the [Simulated DGP PR template](https://github.com/Statsinference/Statistical-Intelligence-Arena/blob/main/.github/PULL_REQUEST_TEMPLATE/simulated-dgp.md) to show the structural equations in the PR description. For causal inference domains, also include the DAG.
For real datasets, use the [Real-data PR template](../.github/PULL_REQUEST_TEMPLATE/real-data.md) to link both files and report validation results. Commit the two source files; downloaded data and generated packages stay in Git-ignored local directories.

If a simulation is intended for official evaluation or source data have restricted access, arrange review of the protected materials with a maintainer.
