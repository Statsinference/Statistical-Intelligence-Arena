# Contribute data to StatArena

**Submit one simulated design or one real dataset per pull request.** Choose a track and use its guide and templates.

| Track | What to propose | Start here |
| --- | --- | --- |
| Simulated DGP | A data-generating process with a statistical target and a reproducible reference value | [Guide](simulated-dgp/README.md) · [Template](simulated-dgp/TEMPLATE.md) · [JASA example](simulated-dgp/EXAMPLE.md) · [PR template](../../.github/PULL_REQUEST_TEMPLATE/simulated-dgp.md) |
| Real dataset | A Markdown proposal and `dataset.py` together in one dataset folder | [Guide](real-data/README.md) · [Proposal template](real-data/TEMPLATE.md) · [Python template](real-data/DATASET_TEMPLATE.py) · [Example](real-data/EXAMPLE.md) · [PR template](../../.github/PULL_REQUEST_TEMPLATE/real-data.md) |

## Open a pull request

1. Create a branch from `main` in your fork of the [StatArena repository](https://github.com/Statsinference/Statistical-Intelligence-Arena). If you have write access, you can create the branch in StatArena directly.
2. Complete the track's templates, retaining the Markdown headings. Use an ID made of lowercase letters, digits and hyphens, and the paths below.
3. Run the track's local checks. For real data, [check the submission, build the package and verify loading](../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#4-build-check-and-load-locally). Commit the contribution files.
4. [Open a PR](https://github.com/Statsinference/Statistical-Intelligence-Arena/compare) against `main` using the track's PR template above. For simulations, include the equation preview and, for causal inference domains, a DAG. For real data, link both files and report validation results. Confirm that **Files changed** concerns one contribution, then address the precheck and reviewer comments in that PR.

| Track | Files to commit |
| --- | --- |
| Simulated DGP | `website/data-submissions/simulated-dgp/submissions/<dataset-id>.md` |
| Real dataset | `website/data-submissions/real-data/submissions/<dataset-id>/<dataset-id>.md` and `dataset.py` in the same folder |

## Materials and access

For real datasets, the definition retrieves the documented source. Downloads and generated packages stay in the Git-ignored `raw-cache/` and `data-warehouse/` directories under `website/data-submissions/real-data/`.

For simulations, arrange review of protected evaluation generators, exact parameters, seeds and case-specific truths through the agreed channel.

## Review

The **Website data contribution precheck** verifies paths and required sections. For real data, it also checks the two-file layout and Python syntax/declarations, without running the definition or downloading data. Reviewers assess source evidence, interpretation and local build results; simulation reviews assess the design and reference values. A maintainer decides whether to merge. See the [reviewer checklist](REVIEWING.md).
