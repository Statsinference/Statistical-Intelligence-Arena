"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

RED_FIELDS = (
    Field('fixed acidity', 'number', 'Fixed acidity.', unit='g/L tartaric acid'),
    Field('volatile acidity', 'number', 'Volatile acidity.', unit='g/L acetic acid'),
    Field('citric acid', 'number', 'Citric acid.', unit='g/L'),
    Field('residual sugar', 'number', 'Residual sugar.', unit='g/L'),
    Field('chlorides', 'number', 'Chlorides.', unit='g/L sodium chloride'),
    Field('free sulfur dioxide', 'number', 'Free sulfur dioxide.', unit='mg/L'),
    Field('total sulfur dioxide', 'number', 'Total sulfur dioxide.', unit='mg/L'),
    Field('density', 'number', 'Density.', unit='g/cm³'),
    Field('pH', 'number', 'Ph.'),
    Field('sulphates', 'number', 'Sulphates.', unit='g/L potassium sulphate'),
    Field('alcohol', 'number', 'Alcohol.', unit='% by volume'),
    Field('quality', 'integer', 'score between 0 and 10.'),
)

DATASET = DatasetDefinition(
    dataset_id='wine-quality-uci-186',
    version='1.0.0',
    title='Wine Quality',
    description='Portuguese Vinho Verde red and white samples were evaluated by laboratory measurements and sensory assessments.',
    homepage='https://archive.ics.uci.edu/dataset/186/wine+quality',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Cortez et al. (2009), Modeling wine preferences by data mining from physicochemical properties. UCI dataset DOI 10.24432/C56S3T',
    download_description='UCI accession 186 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/186/wine+quality.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/186/wine+quality.zip'),
    ),
    tables=(
        TableSpec(
            name='red',
            source_file='source.zip',
            description='One wine sample with laboratory measurements and a sensory quality score.',
            fields=RED_FIELDS,
            expected_rows=1599,
            archive_member='winequality-red.csv',
            delimiter=';',
        ),
        TableSpec(
            name='white',
            source_file='source.zip',
            description='One wine sample with laboratory measurements and a sensory quality score.',
            fields=RED_FIELDS,
            expected_rows=4898,
            archive_member='winequality-white.csv',
            delimiter=';',
        ),
    ),
    notes=(
        'The sensory quality score is ordered. Physicochemical measurements retain their original units.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
