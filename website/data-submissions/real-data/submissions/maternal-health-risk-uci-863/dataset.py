"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

FIELDS = (
    Field('Age', 'integer', 'Age during pregnancy.', unit='years'),
    Field('SystolicBP', 'integer', 'Systolic blood pressure.', unit='mmHg'),
    Field('DiastolicBP', 'integer', 'Diastolic blood pressure.', unit='mmHg'),
    Field('BS', 'number', 'Measured blood glucose concentration. The provider does not specify fasting status for each record.', unit='mmol/L'),
    Field('BodyTemp', 'number', 'Body temperature.', unit='°F'),
    Field('HeartRate', 'integer', 'Resting heart rate as described by the provider.', unit='beats/min'),
    Field('RiskLevel', 'string', "Provider's predicted maternal risk category based on the measurements. The assignment rule for this release is unspecified.", codes={'low risk': 'Low risk', 'mid risk': 'Mid risk', 'high risk': 'High risk'}),
)

DATASET = DatasetDefinition(
    dataset_id='maternal-health-risk-uci-863',
    version='1.0.0',
    title='Maternal Health Risk',
    description='The provider reports maternal monitoring measurements from rural hospitals, community clinics and maternal care centers in Bangladesh.',
    homepage='https://archive.ics.uci.edu/dataset/863/maternal+health+risk',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Ahmed et al., Review and Analysis of Risk Factor of Maternal Health in Remote Area Using the Internet of Things. UCI dataset DOI 10.24432/C5DP5D',
    download_description='UCI accession 863 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/863/maternal+health+risk.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/863/maternal+health+risk.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One released maternal monitoring record with vital signs and assigned risk.',
            fields=FIELDS,
            expected_rows=1014,
            archive_member='Maternal Health Risk Data Set.csv',
        ),
    ),
    notes=(
        'The 1,014 deposited data rows are retained. The provider page lists 1,013. Patient identity and the procedure that assigned each risk label are unspecified.',
        'The risk label is an assessment derived from the inputs, not an observed maternal outcome. Repeated records are retained and cannot be matched to distinct patients.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
