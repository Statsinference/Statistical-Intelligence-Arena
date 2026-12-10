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
    Field('CIC0', 'number', 'Complementary information content index for zero-order molecular neighbourhood symmetry.'),
    Field('SM1_Dz(Z)', 'number', 'First spectral moment of the Barysz matrix weighted by atomic number.'),
    Field('GATS1i', 'number', 'Lag-one Geary autocorrelation weighted by atomic ionization potential.'),
    Field('NdsCH', 'integer', 'Number of atoms of the dsCH electrotopological atom type.'),
    Field('NdssC', 'integer', 'Number of atoms of the dssC electrotopological atom type.'),
    Field('MLOGP', 'number', 'Moriguchi estimate of the logarithm of the octanol–water partition coefficient.'),
    Field('LC50', 'number', 'Negative base-10 logarithm of the molar concentration causing 50% mortality over 96 hours in fathead minnows.', unit='-log10(mol/L)'),
)

DATASET = DatasetDefinition(
    dataset_id='qsar-fish-toxicity-uci-504',
    version='1.0.0',
    title='QSAR fish toxicity',
    description='The release links calculated chemical descriptors to acute toxicity measurements for fathead minnows.',
    homepage='https://archive.ics.uci.edu/dataset/504/qsar+fish+toxicity',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI QSAR fish toxicity source documentation. UCI dataset DOI 10.24432/C5JG7B',
    download_description='UCI accession 504 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/504/qsar+fish+toxicity.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/504/qsar+fish+toxicity.zip'),
    ),
    tables=(
        TableSpec(
            name='chemicals',
            source_file='source.zip',
            description='One chemical with a reported 96-hour fathead minnow acute toxicity endpoint.',
            fields=FIELDS,
            expected_rows=908,
            archive_member='qsar_fish_toxicity.csv',
            delimiter=';',
        ),
    ),
    notes=(
        'The 96-hour LC50 is reported for each chemical. The UCI table supplies no chemical identifier, fish identifier, or assay-run identifier.',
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
