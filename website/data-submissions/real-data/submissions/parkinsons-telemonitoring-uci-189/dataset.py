"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

FIELDS = (
    Field('subject#', 'integer', 'Integer that uniquely identifies each subject.'),
    Field('age', 'integer', 'Subject age.', unit='years'),
    Field('sex', 'integer', "Subject sex '0' - male, '1' - female."),
    Field('test_time', 'number', 'Time since recruitment into the trial. The integer part is the number of days since recruitment.', unit='days'),
    Field('motor_UPDRS', 'number', "Clinician's motor UPDRS score, linearly interpolated."),
    Field('total_UPDRS', 'number', "Clinician's total UPDRS score, linearly interpolated."),
    Field('Jitter(%)', 'number', 'Several measures of variation in fundamental frequency.'),
    Field('Jitter(Abs)', 'number', 'Several measures of variation in fundamental frequency.'),
    Field('Jitter:RAP', 'number', 'Several measures of variation in fundamental frequency.'),
    Field('Jitter:PPQ5', 'number', 'Several measures of variation in fundamental frequency.'),
    Field('Jitter:DDP', 'number', 'Several measures of variation in fundamental frequency.'),
    Field('Shimmer', 'number', 'Several measures of variation in amplitude.'),
    Field('Shimmer(dB)', 'number', 'Several measures of variation in amplitude.'),
    Field('Shimmer:APQ3', 'number', 'Several measures of variation in amplitude.'),
    Field('Shimmer:APQ5', 'number', 'Several measures of variation in amplitude.'),
    Field('Shimmer:APQ11', 'number', 'Several measures of variation in amplitude.'),
    Field('Shimmer:DDA', 'number', 'Several measures of variation in amplitude.'),
    Field('NHR', 'number', 'Two measures of ratio of noise to tonal components in the voice.'),
    Field('HNR', 'number', 'Two measures of ratio of noise to tonal components in the voice.'),
    Field('RPDE', 'number', 'A nonlinear dynamical complexity measure.'),
    Field('DFA', 'number', 'Signal fractal scaling exponent.'),
    Field('PPE', 'number', 'A nonlinear measure of fundamental frequency variation.'),
)

DATASET = DatasetDefinition(
    dataset_id='parkinsons-telemonitoring-uci-189',
    version='1.0.0',
    title='Parkinsons Telemonitoring',
    description='A telemonitoring study collected voice recordings from people with early Parkinson’s disease during a six-month trial.',
    homepage='https://archive.ics.uci.edu/dataset/189/parkinsons+telemonitoring',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Tsanas et al. (2010), Accurate telemonitoring of Parkinson’s disease progression by noninvasive speech tests. UCI dataset DOI 10.24432/C5ZS3N',
    download_description='UCI accession 189 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/189/parkinsons+telemonitoring.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/189/parkinsons+telemonitoring.zip'),
    ),
    tables=(
        TableSpec(
            name='voice_recordings',
            source_file='source.zip',
            description='One voice recording associated with time since recruitment and motor score estimates.',
            fields=FIELDS,
            expected_rows=5875,
            archive_member='parkinsons_updrs.data',
        ),
    ),
    notes=(
        'The source interpolated UPDRS scores between clinic assessments. The recorded score is not a new direct clinical exam at each vocal measurement.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
