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
    Field('A1', 'string', 'Anonymized credit application field A1.', nullable=True, missing_values=('?',)),
    Field('A2', 'number', 'Anonymized credit application field A2.', nullable=True, missing_values=('?',)),
    Field('A3', 'number', 'Anonymized credit application field A3.'),
    Field('A4', 'string', 'Anonymized credit application field A4.', nullable=True, missing_values=('?',)),
    Field('A5', 'string', 'Anonymized credit application field A5.', nullable=True, missing_values=('?',)),
    Field('A6', 'string', 'Anonymized credit application field A6.', nullable=True, missing_values=('?',)),
    Field('A7', 'string', 'Anonymized credit application field A7.', nullable=True, missing_values=('?',)),
    Field('A8', 'number', 'Anonymized credit application field A8.'),
    Field('A9', 'string', 'Anonymized credit application field A9.'),
    Field('A10', 'string', 'Anonymized credit application field A10.'),
    Field(
        'A11',
        'string',
        'Anonymized numeric attribute stored as text to preserve the source’s leading zeros.',
    ),
    Field('A12', 'string', 'Anonymized credit application field A12.'),
    Field('A13', 'string', 'Anonymized credit application field A13.'),
    Field(
        'A14',
        'string',
        'Anonymized numeric attribute stored as text to preserve the source’s leading zeros.',
        nullable=True,
        missing_values=('?',),
    ),
    Field('A15', 'integer', 'Anonymized credit application field A15.'),
    Field(
        'A16',
        'string',
        'Anonymized credit application class. The codebook gives the two symbols and their counts.',
        codes={'+': 'positive class', '-': 'negative class'},
    ),
)

DATASET = DatasetDefinition(
    dataset_id='credit-approval-uci-27',
    version='1.0.0',
    title='Credit Approval',
    description='The donated release contains credit-card application records. The provider masked feature names and category meanings.',
    homepage='https://archive.ics.uci.edu/dataset/27/credit+approval',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Credit Approval source codebook. UCI dataset DOI 10.24432/C5FS30',
    download_description='UCI accession 27 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/27/credit+approval.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/27/credit+approval.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One credit application.',
            fields=FIELDS,
            expected_rows=690,
            archive_member='crx.data',
        ),
    ),
    notes=(
        'The model uses the 690-record CRX table. The same archive separately documents a 125-example Japanese Credit Screening release in Lisp format.',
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
