"""Define source downloads, table schemas and the local-file reader.

Copy to website/data-submissions/real-data/submissions/<dataset-id>/dataset.py.
Replace placeholder values and comments; remove unused examples.
For source inspection and validation, see:
https://github.com/Statsinference/Statistical-Intelligence-Arena/blob/main/dgp-submissions/docs/REAL_DATA_PROBLEM.md
"""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table


DATASET = DatasetDefinition(
    dataset_id="your-dataset-id",  # TODO: Match the folder and Markdown filename.
    version="1.0.0",  # Package version; increase when the source or definition changes.
    title="TODO: Dataset title",
    description="TODO: What was observed, and what each table represents.",
    homepage="https://example.org",  # TODO: Original provider's dataset page.
    license="TODO: Source license identifier",
    license_url="https://example.org/license",  # TODO: Original license URL.
    citation="TODO: Original study and data release citation",
    download_description="TODO: Provider release (state if unversioned), where to obtain it and files used.",
    # One Download per downloaded file; an archive counts as one download.
    downloads=(
        Download(
            name="source.zip",  # Local cache filename; use data.csv for a direct CSV.
            url="https://example.org/source.zip",  # TODO: Direct download URL.
        ),
    ),
    # One TableSpec per output table; several tables may share a download.
    tables=(
        TableSpec(
            name="records",  # Unique output name; use in the proposal and data.table(...).
            source_file="source.zip",  # Must match a Download.name.
            archive_member="data.csv",  # TODO: Original member path; None for a direct CSV.
            description="TODO: Meaning of one row and any source identifier.",
            expected_rows=None,  # Set the inspected row count when known; otherwise keep None.
            # CSV defaults: delimiter="," and encoding="utf-8-sig"; override if needed.
            fields=(
                # TODO: Replace this example with every source column in its original order.
                # Types: "integer", "number" or "string". The builder adds _record_id.
                Field("TODO: Source column name", "number", "TODO: Meaning of this column"),
                # Adapt these examples; add units and codes only where documented.
                # Field("person_id", "string", "Source person identifier"),
                # Field("time", "number", "Follow-up duration", unit="days"),
                # Field("status", "integer", "Recorded status", codes={0: "no", 1: "yes"}),
                # For missing values, set nullable=True and list the source's markers.
                # Field("amount", "number", "Amount", nullable=True, missing_values=("", "-999")),
            ),
        ),
    ),
    notes=(),  # Add short source or parsing notes when useful; keep evidence in the proposal.
)


def read_tables(paths):
    """Return {TableSpec.name: DataFrame}; paths is keyed by Download.name.

    This reader handles CSVs with a header row, directly or inside ZIPs.
    For other layouts, replace it with a reader using the supplied local paths.
    Preserve source values, columns, row order and missing markers.
    """
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
