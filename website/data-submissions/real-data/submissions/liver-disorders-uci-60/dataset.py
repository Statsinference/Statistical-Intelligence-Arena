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
    Field('mcv', 'integer', 'mean corpuscular volume.'),
    Field('alkphos', 'integer', 'alkaline phosphotase.'),
    Field('sgpt', 'integer', 'alanine aminotransferase.'),
    Field('sgot', 'integer', 'aspartate aminotransferase.'),
    Field('gammagt', 'integer', 'gamma-glutamyl transpeptidase.'),
    Field('drinks', 'number', 'number of half-pint equivalents of alcoholic beverages drunk per day.'),
    Field('selector', 'integer', 'field created by the BUPA researchers to split the data into train/test sets.', codes={1: 'source partition 1', 2: 'source partition 2'}),
)

DATASET = DatasetDefinition(
    dataset_id='liver-disorders-uci-60',
    version='1.0.0',
    title='Liver Disorders',
    description='BUPA Medical Research supplied blood tests and alcohol consumption records for male participants.',
    homepage='https://archive.ics.uci.edu/dataset/60/liver+disorders',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Liver Disorders source documentation. UCI dataset DOI 10.24432/C54G67',
    download_description='UCI accession 60 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/60/liver+disorders.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/60/liver+disorders.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One male participant with blood tests and reported alcohol consumption.',
            fields=FIELDS,
            expected_rows=345,
            archive_member='bupa.data',
        ),
    ),
    notes=(
        'The blood tests are measured values. The drinks field is reported consumption, and the selector is a source file attribute.',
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
