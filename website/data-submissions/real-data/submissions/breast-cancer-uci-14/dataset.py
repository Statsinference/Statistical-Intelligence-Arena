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
    Field('Class', 'string', 'Recorded recurrence class: no-recurrence-events or recurrence-events.'),
    Field('age', 'string', 'Patient age band in years.', unit='years'),
    Field('menopause', 'string', 'lt40, ge40, premeno.'),
    Field('tumor-size', 'string', 'Source tumor-size band. The publisher does not specify the unit.'),
    Field('inv-nodes', 'string', 'Source interval for the count of involved nodes.'),
    Field('node-caps', 'string', 'Recorded node-capsule involvement flag: yes or no.', nullable=True, missing_values=('?',)),
    Field('deg-malig', 'integer', 'Recorded malignancy grade (1, 2, or 3). The source does not give the grading criteria.'),
    Field('breast', 'string', 'Affected breast side: left or right.'),
    Field('breast-quad', 'string', 'Tumor quadrant within the affected breast, or central position.', nullable=True, missing_values=('?',)),
    Field('irradiat', 'string', 'Recorded irradiation flag: yes or no.'),
)

DATASET = DatasetDefinition(
    dataset_id='breast-cancer-uci-14',
    version='1.0.0',
    title='Breast Cancer',
    description='The University Medical Centre, Institute of Oncology in Ljubljana supplied patient records with breast cancer recurrence status.',
    homepage='https://archive.ics.uci.edu/dataset/14/breast+cancer',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='University Medical Centre, Institute of Oncology, Ljubljana. Data provided by M. Zwitter and M. Soklic. UCI dataset DOI 10.24432/C51P4M',
    download_description='UCI accession 14 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/14/breast+cancer.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/14/breast+cancer.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One patient case from the Ljubljana oncology data.',
            fields=FIELDS,
            expected_rows=286,
            archive_member='breast-cancer.data',
        ),
    ),
    notes=(
        'The two recurrence classes describe recorded events. They do not establish a common follow-up window.',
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
