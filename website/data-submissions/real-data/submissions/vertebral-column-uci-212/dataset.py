"""Build the documented source release from its public publisher file."""

import re
from io import BytesIO, StringIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    return BytesIO(data)


def _arff(source, encoding):
    text = source.getvalue().decode(encoding)
    attributes = []
    for line in text.splitlines():
        match = re.match(r"^\s*@attribute\s+([^\s]+)", line, re.I)
        if match:
            attributes.append(match[1].strip("'\""))
    data = re.split(r"(?im)^\s*@data\s*$", text, maxsplit=1)[1]
    source = StringIO(data)
    columns = attributes
    return source, columns


BIOMECHANICAL_FIELDS = (
    Field('pelvic_incidence', 'number', 'Angle between the perpendicular to the S1 endplate at its midpoint and the line from that midpoint to the hip axis.', unit='degrees'),
    Field('pelvic_tilt', 'number', 'Angle between vertical and the line connecting the hip axis to the midpoint of the S1 endplate.', unit='degrees'),
    Field('lumbar_lordosis_angle', 'number', 'Sagittal angular measure of lumbar spine curvature. The archive does not identify the endpoint vertebrae.', unit='degrees'),
    Field('sacral_slope', 'number', 'Angle between horizontal and the superior S1 endplate.', unit='degrees'),
    Field('pelvic_radius', 'number', 'Distance from the hip axis to the posterior point of the S1 endplate. The biomechanical reference reports this length in millimetres.'),
    Field('degree_spondylolisthesis', 'number', 'Quantitative measure of vertebral slip. The acquisition and reporting scale is unspecified in the UCI archive.'),
)

BINARY_LABELS_FIELDS = BIOMECHANICAL_FIELDS + (
    Field('class', 'string', 'Binary clinical label.', codes={'Abnormal': 'Hernia or spondylolisthesis', 'Normal': 'Normal'}),
)

THREE_CLASSES_FIELDS = BIOMECHANICAL_FIELDS + (
    Field('class', 'string', 'Three-class clinical label.', codes={'Hernia': 'Disk hernia', 'Spondylolisthesis': 'Spondylolisthesis', 'Normal': 'Normal'}),
)

DATASET = DatasetDefinition(
    dataset_id='vertebral-column-uci-212',
    version='1.0.0',
    title='Vertebral Column',
    description='Henrique da Mota assembled these measurements at the Group of Applied Research in Orthopaedics in Lyon, France.',
    homepage='https://archive.ics.uci.edu/dataset/212/vertebral+column',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Vertebral Column source documentation. UCI dataset DOI 10.24432/C5K89B',
    download_description='UCI accession 212 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/212/vertebral+column.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/212/vertebral+column.zip'),
    ),
    tables=(
        TableSpec(
            name='binary_labels',
            source_file='source.zip',
            description='One orthopedic patient’s biomechanical measurements and a clinical class.',
            fields=BINARY_LABELS_FIELDS,
            expected_rows=310,
            archive_member='column_2C_weka.arff',
        ),
        TableSpec(
            name='three_classes',
            source_file='source.zip',
            description='One orthopedic patient’s biomechanical measurements and a clinical class.',
            fields=THREE_CLASSES_FIELDS,
            expected_rows=310,
            archive_member='column_3C_weka.arff',
        ),
    ),
    notes=(
        'The two ARFF tables have identical measurements in file order. The binary view merges Hernia and Spondylolisthesis into Abnormal. The source also includes headerless .dat representations rounded to two decimal places with abbreviated diagnosis labels.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in DATASET.tables:
        source, columns = _arff(_member(paths[spec.source_file], spec.archive_member), spec.encoding)
        frame = pd.read_csv(
            source, sep=spec.delimiter, encoding=spec.encoding,
            header=None, names=columns, skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
