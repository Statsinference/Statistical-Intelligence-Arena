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
    Field('class', 'string', 'Annotated exon-intron, intron-exon or neither category.'),
    Field('instancename', 'string', 'Example identifier in the original sequence file.'),
    Field('sequence', 'string', 'Source sequence window with 60 bases.'),
)

DATASET = DatasetDefinition(
    dataset_id='primate-splice-junctions-uci-69',
    version='1.0.0',
    title='Molecular Biology (Splice-junction Gene Sequences)',
    description='The source sequence fragments and annotations were drawn from GenBank primate records.',
    homepage='https://archive.ics.uci.edu/dataset/69/molecular+biology+splice+junction+gene+sequences',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Noordewier, Towell and Shavlik, Molecular Biology (Splice-junction Gene Sequences). UCI dataset DOI 10.24432/C5M888',
    download_description='UCI accession 69 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/69/molecular+biology+splice+junction+gene+sequences.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/69/molecular+biology+splice+junction+gene+sequences.zip'),
    ),
    tables=(
        TableSpec(
            name='sequences',
            source_file='source.zip',
            description='One 60-character sequence window with a splice-junction annotation.',
            fields=FIELDS,
            expected_rows=3190,
            archive_member='splice.data',
        ),
    ),
    notes=(
        'The data release includes positive junctions and annotated non-junction examples. Padding around comma-separated text is retained as delivered.',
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
