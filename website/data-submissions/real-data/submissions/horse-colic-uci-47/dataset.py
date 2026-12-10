"""Build the documented source release from its public publisher file."""

from io import BytesIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    return BytesIO(data)


SOURCE_DATA_FIELDS = (
    Field('surgery', 'integer', 'Whether the horse underwent surgery.', nullable=True, missing_values=('?',), codes={1: 'surgery', 2: 'treated without surgery'}),
    Field('age', 'integer', 'Source age group. The codebook gives 1 for adult and 2 for young, while the files contain 1 and 9.'),
    Field('hospital_number', 'string', 'Hospital case number. The source allows the same number to appear more than once.'),
    Field('rectal_temperature', 'number', 'Rectal temperature.', nullable=True, missing_values=('?',)),
    Field('pulse', 'integer', 'Pulse.', nullable=True, missing_values=('?',)),
    Field('respiratory_rate', 'integer', 'Respiratory rate.', nullable=True, missing_values=('?',)),
    Field('temperature_of_extremities', 'integer', 'Temperature of extremities.', nullable=True, missing_values=('?',)),
    Field('peripheral_pulse', 'integer', 'Peripheral pulse.', nullable=True, missing_values=('?',)),
    Field('mucous_membranes', 'integer', 'Mucous membranes.', nullable=True, missing_values=('?',)),
    Field('capillary_refill_time', 'integer', 'Capillary refill time.', nullable=True, missing_values=('?',)),
    Field('pain', 'integer', 'Pain.', nullable=True, missing_values=('?',)),
    Field('peristalsis', 'integer', 'Peristalsis.', nullable=True, missing_values=('?',)),
    Field('abdominal_distension', 'integer', 'Abdominal distension.', nullable=True, missing_values=('?',)),
    Field('nasogastric_tube', 'integer', 'Nasogastric tube.', nullable=True, missing_values=('?',)),
    Field('nasogastric_reflux', 'integer', 'Nasogastric reflux.', nullable=True, missing_values=('?',)),
    Field('nasogastric_reflux_ph', 'number', 'Nasogastric reflux ph.', nullable=True, missing_values=('?',)),
    Field('rectal_examination_feces', 'integer', 'Rectal examination feces.', nullable=True, missing_values=('?',)),
    Field('abdomen', 'integer', 'Abdomen.', nullable=True, missing_values=('?',)),
    Field('packed_cell_volume', 'number', 'Packed cell volume.', nullable=True, missing_values=('?',)),
    Field('total_protein', 'number', 'Total protein.', nullable=True, missing_values=('?',)),
    Field('abdominocentesis_appearance', 'integer', 'Abdominocentesis appearance.', nullable=True, missing_values=('?',)),
    Field('abdominocentesis_total_protein', 'number', 'Abdominocentesis total protein.', nullable=True, missing_values=('?',)),
    Field('outcome', 'integer', 'Recorded eventual outcome for the horse.', nullable=True, missing_values=('?',), codes={1: 'lived', 2: 'died', 3: 'euthanized'}),
    Field('surgical_lesion', 'integer', 'Retrospective classification of whether the lesion was surgical, based on operation or autopsy.', codes={1: 'yes', 2: 'no'}),
    Field('lesion_code_1', 'string', 'Complete source lesion code 1. Preserved as text, including leading zeros.'),
    Field('lesion_code_2', 'string', 'Complete source lesion code 2. Preserved as text, including leading zeros.'),
    Field('lesion_code_3', 'string', 'Complete source lesion code 3. Preserved as text, including leading zeros.'),
    Field('cp_data', 'integer', 'Source flag for pathology data availability. Pathology measurements are outside the release.', codes={1: 'yes', 2: 'no'}),
)

DATASET = DatasetDefinition(
    dataset_id='horse-colic-uci-47',
    version='1.0.0',
    title='Horse Colic',
    description='The veterinary release records horses evaluated for colic and includes examination, treatment and outcomes.',
    homepage='https://archive.ics.uci.edu/dataset/47/horse+colic',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Horse Colic source codebook. UCI dataset DOI 10.24432/C58W23',
    download_description='UCI accession 47 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/47/horse+colic.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/47/horse+colic.zip'),
    ),
    tables=(
        TableSpec(
            name='source_data',
            source_file='source.zip',
            description='One hospital case for a horse assessed for colic.',
            fields=SOURCE_DATA_FIELDS,
            expected_rows=300,
            archive_member='horse-colic.data',
        ),
        TableSpec(
            name='source_test',
            source_file='source.zip',
            description='One hospital case for a horse assessed for colic.',
            fields=SOURCE_DATA_FIELDS,
            expected_rows=68,
            archive_member='horse-colic.test',
        ),
    ),
    notes=(
        'The source data and test files share three hospital numbers. The three lesion columns each hold a complete code.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in DATASET.tables:
        frame = pd.read_csv(
            _member(paths[spec.source_file], spec.archive_member), sep=r"\s+", encoding=spec.encoding,
            header=None, names=[field.name for field in spec.fields], skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
