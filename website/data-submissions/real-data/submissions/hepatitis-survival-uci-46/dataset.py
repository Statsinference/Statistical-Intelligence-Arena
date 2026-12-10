"""Build the documented source release from its public publisher file."""

from io import BytesIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    return BytesIO(data)


FIELDS = (
    Field('Class', 'integer', 'Vital status (1 died, 2 survived).', codes={1: 'died', 2: 'survived'}),
    Field('Age', 'integer', 'Patient age in years.'),
    Field('Sex', 'integer', 'Patient sex category. The source names male and female, and downstream documentation conflicts about the direction of numeric codes.'),
    Field('Steroid', 'integer', 'Whether steroid use was recorded. Downstream documentation conflicts about the direction of numeric codes.', nullable=True, missing_values=('?',)),
    Field('Antivirals', 'integer', 'Whether the patient was on antivirals.', codes={1: 'yes', 2: 'no'}),
    Field('Fatigue', 'integer', 'Whether the patient reported fatigue.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('Malaise', 'integer', 'Whether the patient reported malaise.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('Anorexia', 'integer', 'Whether anorexia was recorded.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('Liver Big', 'integer', 'Whether liver enlargement was recorded on examination. Downstream documentation conflicts about the direction of numeric codes.', nullable=True, missing_values=('?',)),
    Field('Liver Firm', 'integer', 'Whether a firm liver was recorded on examination.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('Spleen Palpable', 'integer', 'Whether the spleen was palpable on examination.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('Spiders', 'integer', 'Whether spider veins were visible.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('Ascites', 'integer', 'Whether ascites was visible.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('Varices', 'integer', 'Whether varices were visible.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('Bilirubin', 'number', 'Continuous blood bilirubin measurement. The codebook lists example discretization cut points.', nullable=True, missing_values=('?',)),
    Field('Alk Phosphate', 'integer', 'Alkaline phosphatase.', nullable=True, missing_values=('?',)),
    Field('Sgot', 'integer', 'Serum aspartate aminotransferase.', nullable=True, missing_values=('?',)),
    Field('Albumin', 'number', 'Albumin.', nullable=True, missing_values=('?',)),
    Field('Protime', 'integer', 'Prothrombin time.', nullable=True, missing_values=('?',)),
    Field('Histology', 'integer', 'Whether histology was performed, as described in the accompanying test-cost study.', codes={1: 'no', 2: 'yes'}),
)

DATASET = DatasetDefinition(
    dataset_id='hepatitis-survival-uci-46',
    version='1.0.0',
    title='Hepatitis',
    description='The clinical release supplied through G. Gong at Carnegie Mellon contains hepatitis patient characteristics and vital status.',
    homepage='https://archive.ics.uci.edu/dataset/46/hepatitis',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Hepatitis source documentation. UCI dataset DOI 10.24432/C5Q59J',
    download_description='UCI accession 46 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/46/hepatitis.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/46/hepatitis.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One patient record with hepatitis survival status.',
            fields=FIELDS,
            expected_rows=155,
            archive_member='hepatitis.data',
        ),
    ),
    notes=(
        'The two status codes represent death and survival. Recorded medication indicators alone do not establish assignment.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_csv(
            _member(paths[spec.source_file], spec.archive_member), sep=spec.delimiter, encoding=spec.encoding,
            header=None, names=[field.name for field in spec.fields], skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
