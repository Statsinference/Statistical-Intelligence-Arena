# Real-data dataset contribution

**Proposal:** [Link `website/data-submissions/real-data/submissions/<dataset-id>/<dataset-id>.md`.]

**Definition:** [Link `website/data-submissions/real-data/submissions/<dataset-id>/dataset.py`.]

**Summary:** [Briefly describe the source and coverage. Link any unresolved questions in the proposal.]

**Local validation:**

- **Submission check:** [Command and result.]
- **Build and package check:** [Commands and results, package version and output table sizes.]
- **Loading:** [Tables loaded and whether the displayed records match the proposal's preview.]

## Checklist

- [ ] This PR concerns one `submissions/<dataset-id>/` folder whose final contents are `<dataset-id>.md` and `dataset.py`.
- [ ] The folder, Markdown filename and `DATASET.dataset_id` match; the proposal retains the four template sections and both files have no unfinished prompts.
- [ ] Downloaded files, caches and generated packages are excluded. If migrating a ZIP entry, this PR removes that dataset's old ZIP.
- [ ] Source evidence supports the collection details, field definitions, missing codes and table relationships; unresolved issues are recorded.
- [ ] Source access, attribution and reuse conditions are documented.
