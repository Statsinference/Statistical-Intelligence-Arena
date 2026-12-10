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
    Field('Id_number', 'integer', 'Source specimen identifier.'),
    Field('RI', 'number', 'Refractive index.'),
    Field('Na', 'number', 'Mass percentage of the corresponding sodium oxide.', unit='wt% as oxide'),
    Field('Mg', 'number', 'Mass percentage of the corresponding magnesium oxide.', unit='wt% as oxide'),
    Field('Al', 'number', 'Mass percentage of the corresponding aluminium oxide.', unit='wt% as oxide'),
    Field('Si', 'number', 'Mass percentage of the corresponding silicon oxide.', unit='wt% as oxide'),
    Field('K', 'number', 'Mass percentage of the corresponding potassium oxide.', unit='wt% as oxide'),
    Field('Ca', 'number', 'Mass percentage of the corresponding calcium oxide.', unit='wt% as oxide'),
    Field('Ba', 'number', 'Mass percentage of the corresponding barium oxide.', unit='wt% as oxide'),
    Field('Fe', 'number', 'Mass percentage of the corresponding iron oxide.', unit='wt% as oxide'),
    Field('Type_of_glass', 'integer', 'Forensic glass category defined by glass.names.', codes={1: 'Float-processed building window', 2: 'Non-float-processed building window', 3: 'Float-processed vehicle window', 4: 'Non-float-processed vehicle window', 5: 'Container', 6: 'Tableware', 7: 'Headlamp'}),
)

DATASET = DatasetDefinition(
    dataset_id='forensic-glass-uci-42',
    version='1.0.0',
    title='Glass Identification',
    description='The forensic glass release contains refractive-index and composition measurements on glass samples from the UK Home Office Forensic Science Service.',
    homepage='https://archive.ics.uci.edu/dataset/42/glass+identification',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Glass Identification source codebook. UCI dataset DOI 10.24432/C5WW2P',
    download_description='UCI accession 42 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/42/glass+identification.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/42/glass+identification.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One forensic glass specimen.',
            fields=FIELDS,
            expected_rows=214,
            archive_member='glass.data',
        ),
    ),
    notes=(
        'The glass.names codebook defines non-float-processed vehicle windows as type 4. The released data contain zero specimens with that code.',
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
