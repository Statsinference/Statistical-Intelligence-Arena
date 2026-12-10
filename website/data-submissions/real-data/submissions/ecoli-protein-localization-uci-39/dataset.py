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
    Field('Sequence', 'string', 'SWISS-PROT accession.'),
    Field('mcg', 'number', "McGeoch's method for signal sequence recognition."),
    Field('gvh', 'number', "von Heijne's method for signal sequence recognition."),
    Field('lip', 'number', "von Heijne's Signal Peptidase II consensus sequence score."),
    Field('chg', 'number', 'Presence of charge on N-terminus of predicted lipoproteins.'),
    Field('aac', 'number', 'score of discriminant analysis of the amino acid content of outer membrane and periplasmic proteins.'),
    Field('alm1', 'number', 'score of the ALOM membrane spanning region prediction program.'),
    Field('alm2', 'number', 'score of ALOM program after excluding putative cleavable signal regions from the sequence.'),
    Field('class', 'string', 'Subcellular protein localization category.'),
)

DATASET = DatasetDefinition(
    dataset_id='ecoli-protein-localization-uci-39',
    version='1.0.0',
    title='Ecoli',
    description='The release links E. coli proteins to localization categories using SWISS-PROT accessions and sequence-derived scores.',
    homepage='https://archive.ics.uci.edu/dataset/39/ecoli',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Nakai and Kanehisa (1991), Expert system for predicting protein localization sites in Gram-negative bacteria. UCI dataset DOI 10.24432/C5388M',
    download_description='UCI accession 39 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/39/ecoli.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/39/ecoli.zip'),
    ),
    tables=(
        TableSpec(
            name='proteins',
            source_file='source.zip',
            description='One E. coli protein accession and its localization class.',
            fields=FIELDS,
            expected_rows=336,
            archive_member='ecoli.data',
        ),
    ),
    notes=(
        'Samples are proteins, and the numerical fields are descriptors derived from their sequences.',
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
