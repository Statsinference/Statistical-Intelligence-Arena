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
    Field('source_row', 'integer', 'Unlabelled row number in the CSV, described as patient ID/number on UCI. Its use as a stable patient key across releases is undocumented.'),
    Field('Category', 'string', 'Source donor status or hepatitis C diagnostic category.', codes={'0=Blood Donor': 'blood donor', '0s=suspect Blood Donor': 'blood donor suspected of liver disease', '1=Hepatitis': 'hepatitis C', '2=Fibrosis': 'fibrosis in the hepatitis C group', '3=Cirrhosis': 'cirrhosis in the hepatitis C group'}),
    Field('Age', 'integer', 'Age.', unit='years'),
    Field('Sex', 'string', 'Source sex code.', codes={'f': 'female', 'm': 'male'}),
    Field('ALB', 'number', 'Albumin.', nullable=True, missing_values=('NA',), unit='g/L'),
    Field('ALP', 'number', 'Alkaline phosphatase.', nullable=True, missing_values=('NA',), unit='U/L'),
    Field('ALT', 'number', 'Alanine aminotransferase.', nullable=True, missing_values=('NA',), unit='U/L'),
    Field('AST', 'number', 'Aspartate aminotransferase.', unit='U/L'),
    Field('BIL', 'number', 'Bilirubin.', unit='µmol/L'),
    Field('CHE', 'number', 'Cholinesterase.', unit='kU/L'),
    Field('CHOL', 'number', 'Cholesterol.', nullable=True, missing_values=('NA',), unit='mmol/L'),
    Field('CREA', 'number', 'Creatinine.', unit='µmol/L'),
    Field('GGT', 'number', 'Gamma-glutamyl transferase.', unit='U/L'),
    Field('PROT', 'number', 'Total protein.', nullable=True, missing_values=('NA',), unit='g/L'),
)

DATASET = DatasetDefinition(
    dataset_id='hcv-laboratory-data-uci-571',
    version='1.0.0',
    title='HCV data',
    description='The release combines laboratory and demographic records for blood donors and hepatitis C patients.',
    homepage='https://archive.ics.uci.edu/dataset/571/hcv+data',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Hoffmann et al. (2018), Using machine learning techniques to generate laboratory diagnostic pathways. UCI dataset DOI 10.24432/C5D612',
    download_description='UCI accession 571 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/571/hcv+data.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/571/hcv+data.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One blood donor or hepatitis C patient.',
            fields=FIELDS,
            expected_rows=615,
            archive_member='hcvdat0.csv',
        ),
    ),
    notes=(
        'The category encodes donor or disease stage. Collection groups and date fields needed for temporal interpretation are limited.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_csv(
            _member(paths[spec.source_file], spec.archive_member), sep=spec.delimiter, encoding=spec.encoding,
            header=0, names=None, skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        frame = frame.rename(columns={"Unnamed: 0": "source_row"})
        tables[spec.name] = frame
    return tables
