"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

FIELDS = (
    Field('Age', 'integer', 'Age recorded on the questionnaire.'),
    Field('Gender', 'string', 'Gender as coded on the questionnaire.', codes={'Male': 'male', 'Female': 'female'}),
    Field('Polyuria', 'string', 'Frequent or excessive urination as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('Polydipsia', 'string', 'Excessive thirst as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('sudden weight loss', 'string', 'Sudden weight loss as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('weakness', 'string', 'Weakness as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('Polyphagia', 'string', 'Excessive hunger as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('Genital thrush', 'string', 'Genital thrush as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('visual blurring', 'string', 'Blurred vision as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('Itching', 'string', 'Itching as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('Irritability', 'string', 'Irritability as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('delayed healing', 'string', 'Delayed healing as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('partial paresis', 'string', 'Partial weakness or loss of movement as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('muscle stiffness', 'string', 'Muscle stiffness as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('Alopecia', 'string', 'Hair loss as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('Obesity', 'string', 'Obesity as recorded on the questionnaire.', codes={'Yes': 'reported yes', 'No': 'reported no'}),
    Field('class', 'string', 'Source diabetes classification.', codes={'Positive': 'diabetes positive', 'Negative': 'diabetes negative'}),
)

DATASET = DatasetDefinition(
    dataset_id='early-stage-diabetes-risk-prediction-uci-529',
    version='1.0.0',
    title='Early Stage Diabetes Risk Prediction',
    description='Questionnaires were collected from patients at Sylhet Diabetes Hospital, Bangladesh, with clinician approval.',
    homepage='https://archive.ics.uci.edu/dataset/529/early+stage+diabetes+risk+prediction+dataset',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Islam, Ferdousi, Rahman and Bushra, Early Stage Diabetes Risk Prediction Dataset. UCI dataset DOI 10.24432/C5VG8H',
    download_description='UCI accession 529 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/529/early+stage+diabetes+risk+prediction+dataset.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/529/early+stage+diabetes+risk+prediction+dataset.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One patient questionnaire with a diabetes class.',
            fields=FIELDS,
            expected_rows=520,
            archive_member='diabetes_data_upload.csv',
        ),
    ),
    notes=(
        'Exact recruitment sequence and symptom onset times are unavailable in the table.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
