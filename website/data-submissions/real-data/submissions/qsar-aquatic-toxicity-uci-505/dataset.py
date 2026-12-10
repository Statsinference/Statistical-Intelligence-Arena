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
    Field('TPSA(Tot)', 'number', 'Total topological polar surface area, calculated from molecular structure.'),
    Field('SAacc', 'number', 'Surface area associated with hydrogen-bond acceptor atoms.'),
    Field('H-050', 'integer', 'Number of hydrogen atoms bonded to heteroatoms in the H-050 fragment definition.'),
    Field('MLOGP', 'number', 'Moriguchi estimate of the logarithm of the octanol–water partition coefficient.'),
    Field('RDCHI', 'number', 'Randić connectivity index describing molecular size and branching.'),
    Field('GATS1p', 'number', 'Lag-one Geary autocorrelation weighted by atomic polarizability.'),
    Field('nN', 'integer', 'Number of nitrogen atoms in the molecule.'),
    Field('C-040', 'integer', 'Count of carbon-centred fragments of type C-040, associated with electrophilic carbon environments.'),
    Field('LC50', 'number', 'Negative base-10 logarithm of the molar concentration causing 50% mortality over 48 hours in Daphnia magna.', unit='-log10(mol/L)'),
)

DATASET = DatasetDefinition(
    dataset_id='qsar-aquatic-toxicity-uci-505',
    version='1.0.0',
    title='QSAR aquatic toxicity',
    description='The release links calculated chemical descriptors to experimentally measured acute toxicity in Daphnia magna.',
    homepage='https://archive.ics.uci.edu/dataset/505/qsar+aquatic+toxicity',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI QSAR aquatic toxicity dataset and original study. UCI dataset DOI 10.24432/C5SG7H',
    download_description='UCI accession 505 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/505/qsar+aquatic+toxicity.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/505/qsar+aquatic+toxicity.zip'),
    ),
    tables=(
        TableSpec(
            name='chemicals',
            source_file='source.zip',
            description='One chemical with a reported 48-hour Daphnia acute toxicity endpoint.',
            fields=FIELDS,
            expected_rows=546,
            archive_member='qsar_aquatic_toxicity.csv',
            delimiter=';',
        ),
    ),
    notes=(
        'This accession’s 546-row file and the authors’ study describe Daphnia magna. The fish description in the UCI Additional Information refers to a different 908-chemical study.',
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
