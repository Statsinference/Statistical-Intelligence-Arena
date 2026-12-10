"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

FIELDS = (
    Field('date', 'string', 'Calendar date of production in month/day/year order, as written in the CSV.'),
    Field(
        'quarter',
        'string',
        'Within-month reporting segment. Quarter1 through Quarter5 occur in the source.',
    ),
    Field(
        'department',
        'string',
        'Department for the record. Source labels include sweing and two spellings of finishing that differ by a trailing space.',
    ),
    Field('day', 'string', 'Weekday of the report.'),
    Field(
        'team',
        'integer',
        'Source team number. The same numbers occur in different departments and dates.',
    ),
    Field(
        'targeted_productivity',
        'number',
        'Daily productivity target set by management for the team, recorded as a proportion.',
    ),
    Field('smv', 'number', 'Standard Minute Value, the time allotted for the task.', unit='minutes'),
    Field(
        'wip',
        'integer',
        'Count of unfinished items in work in progress. Blank values remain missing.',
        nullable=True,
        missing_values=('',),
    ),
    Field('over_time', 'integer', 'Team overtime as recorded by the publisher.', unit='minutes'),
    Field('incentive', 'integer', 'Financial incentive amount in Bangladeshi taka.', unit='BDT'),
    Field('idle_time', 'number', 'Duration of a production interruption. UCI does not specify a unit.'),
    Field('idle_men', 'integer', 'Number of workers idle during a production interruption.'),
    Field('no_of_style_change', 'integer', 'Count of changes in the style of the product.'),
    Field('no_of_workers', 'number', 'Recorded team staffing level. The release includes fractional values.'),
    Field(
        'actual_productivity',
        'number',
        'Reported team productivity on a proportion scale. Recorded values above 1 are retained.',
    ),
)

DATASET = DatasetDefinition(
    dataset_id='garment-worker-productivity-uci-597',
    version='1.0.0',
    title='Productivity Prediction of Garment Employees',
    description='Factory staff recorded and verified team-level apparel production observations.',
    homepage='https://archive.ics.uci.edu/dataset/597/productivity+prediction+of+garment+employees',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Productivity Prediction of Garment Employees dataset. UCI dataset DOI 10.24432/C51S6D',
    download_description='UCI accession 597 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/597/productivity+prediction+of+garment+employees.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/597/productivity+prediction+of+garment+employees.zip'),
    ),
    tables=(
        TableSpec(
            name='team_records',
            source_file='source.zip',
            description='One reported production record for a garment factory team.',
            fields=FIELDS,
            expected_rows=1197,
            archive_member='garments_worker_productivity.csv',
        ),
    ),
    notes=(
        'Each record is associated with a date, department and team number. The file contains no worker-level identifier.',
        'The raw department labels, Quarter5 records, fractional staffing and actual_productivity above 1 are retained.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
