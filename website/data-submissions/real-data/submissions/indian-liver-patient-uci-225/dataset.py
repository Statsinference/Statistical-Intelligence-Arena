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
    Field('Age', 'integer', 'Age of the patient. Any patient whose age exceeded 89 is listed as being of age "90".', unit='years'),
    Field('Gender', 'string', 'Gender of the patient.'),
    Field('TB', 'number', 'Total Bilirubin.'),
    Field('DB', 'number', 'Direct Bilirubin.'),
    Field('Alkphos', 'integer', 'Alkaline Phosphotase.'),
    Field('Sgpt', 'integer', 'Alamine Aminotransferase.'),
    Field('Sgot', 'integer', 'Aspartate Aminotransferase.'),
    Field('TP', 'number', 'Total Proteins.'),
    Field('ALB', 'number', 'Albumin.'),
    Field('A/G Ratio', 'number', 'Albumin and Globulin Ratio.', nullable=True, missing_values=('',)),
    Field('Selector', 'integer', 'Selector field used to split the data into two sets (labeled by the experts).'),
)

DATASET = DatasetDefinition(
    dataset_id='indian-liver-patient-uci-225',
    version='1.0.0',
    title='ILPD (Indian Liver Patient Dataset)',
    description='The clinical records are from Andhra Pradesh, India, with laboratory values and recorded liver disease classification.',
    homepage='https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Ramana and Venkateswarlu, Indian Liver Patient Dataset. UCI dataset DOI 10.24432/C5D02C',
    download_description='UCI accession 225 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/225/ilpd+indian+liver+patient+dataset.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/225/ilpd+indian+liver+patient+dataset.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One patient record with liver-related blood tests.',
            fields=FIELDS,
            expected_rows=583,
            archive_member='Indian Liver Patient Dataset (ILPD).csv',
            encoding='latin-1',
        ),
    ),
    notes=(
        'The last field, Selector, denotes the stated patient group. It does not represent a sampling weight or a split created here.',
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
