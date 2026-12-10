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
    Field('frequency', 'integer', 'Frequency of the sound measurement.', unit='Hz'),
    Field('attack-angle', 'number', 'Airfoil angle of attack.', unit='degrees'),
    Field('chord-length', 'number', 'Blade section chord length.', unit='m'),
    Field('free-stream-velocity', 'number', 'Free-stream velocity.', unit='m/s'),
    Field('suction-side-displacement-thickness', 'number', 'Suction-side displacement thickness.', unit='m'),
    Field('scaled-sound-pressure', 'number', 'Scaled sound-pressure level.', unit='dB'),
)

DATASET = DatasetDefinition(
    dataset_id='airfoil-self-noise-uci-291',
    version='1.0.0',
    title='Airfoil Self-Noise',
    description='NASA Langley wind-tunnel experiments measured aerodynamic noise from two- and three-dimensional airfoil blade sections.',
    homepage='https://archive.ics.uci.edu/dataset/291/airfoil+self+noise',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Brooks, Pope and Marcolini (1989), Airfoil Self-Noise and Prediction. UCI dataset DOI 10.24432/C5VW2C',
    download_description='UCI accession 291 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/291/airfoil+self+noise.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/291/airfoil+self+noise.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One acoustic measurement at a frequency for a wind-tunnel test configuration.',
            fields=FIELDS,
            expected_rows=1503,
            archive_member='airfoil_self_noise.dat',
        ),
    ),
    notes=(
        'The reported sound pressure is scaled. Rows from a frequency sweep may be dependent.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_csv(
            _member(paths[spec.source_file], spec.archive_member), sep=r"\s+", encoding=spec.encoding,
            header=None, names=[field.name for field in spec.fields], skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
