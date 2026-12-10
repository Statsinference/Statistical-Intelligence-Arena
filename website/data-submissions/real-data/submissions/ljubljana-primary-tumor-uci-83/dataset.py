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
    Field('class', 'integer', 'Source integer code (1–22) for the anatomical site of the primary tumor. See the proposal for the site mapping.'),
    Field('age', 'integer', 'Source age band.', codes={1: 'under 30', 2: '30–59', 3: '60 or above'}),
    Field('sex', 'integer', 'Source sex code.', nullable=True, missing_values=('?',), codes={1: 'male', 2: 'female'}),
    Field('histologic-type', 'integer', 'Source histologic type.', nullable=True, missing_values=('?',), codes={1: 'epidermoid', 2: 'adenocarcinoma', 3: 'anaplastic'}),
    Field('degree-of-diffe', 'integer', 'Source degree of tumor differentiation.', nullable=True, missing_values=('?',), codes={1: 'well', 2: 'fairly', 3: 'poorly'}),
    Field('bone', 'integer', 'Recorded metastasis at the bone site.', codes={1: 'yes', 2: 'no'}),
    Field('bone-marryow', 'integer', 'Recorded metastasis at the bone marrow site.', codes={1: 'yes', 2: 'no'}),
    Field('lung', 'integer', 'Recorded metastasis at the lung site.', codes={1: 'yes', 2: 'no'}),
    Field('pleura', 'integer', 'Recorded metastasis at the pleura site.', codes={1: 'yes', 2: 'no'}),
    Field('peritoneum', 'integer', 'Recorded metastasis at the peritoneum site.', codes={1: 'yes', 2: 'no'}),
    Field('liver', 'integer', 'Recorded metastasis at the liver site.', codes={1: 'yes', 2: 'no'}),
    Field('brain', 'integer', 'Recorded metastasis at the brain site.', codes={1: 'yes', 2: 'no'}),
    Field('skin', 'integer', 'Recorded metastasis at the skin site.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('neck', 'integer', 'Recorded metastasis at the neck site.', codes={1: 'yes', 2: 'no'}),
    Field('supraclavicular', 'integer', 'Recorded metastasis at the supraclavicular site.', codes={1: 'yes', 2: 'no'}),
    Field('axillar', 'integer', 'Recorded metastasis at the axillary site.', nullable=True, missing_values=('?',), codes={1: 'yes', 2: 'no'}),
    Field('mediastinum', 'integer', 'Recorded metastasis at the mediastinum site.', codes={1: 'yes', 2: 'no'}),
    Field('abdominal', 'integer', 'Recorded metastasis at the abdominal region site.', codes={1: 'yes', 2: 'no'}),
)

DATASET = DatasetDefinition(
    dataset_id='ljubljana-primary-tumor-uci-83',
    version='1.0.0',
    title='Primary Tumor',
    description='The Ljubljana oncology institute contributed clinical cases recording primary tumor diagnoses and metastasis locations.',
    homepage='https://archive.ics.uci.edu/dataset/83/primary+tumor',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='University Medical Centre, Institute of Oncology, Ljubljana. Data provided by M. Zwitter and M. Soklic. UCI dataset DOI 10.24432/C5WK5Q',
    download_description='UCI accession 83 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/83/primary+tumor.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/83/primary+tumor.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One oncology case with a primary tumor class and metastasis indicators.',
            fields=FIELDS,
            expected_rows=339,
            archive_member='primary-tumor.data',
        ),
    ),
    notes=(
        'Categorical site flags are preserved. The codebook identifies uncertainty with a question mark.',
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
