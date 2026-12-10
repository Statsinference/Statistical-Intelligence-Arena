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
    Field('Cement (component 1)(kg in a m^3 mixture)', 'number', 'Cement.', unit='kg/m³'),
    Field('Blast Furnace Slag (component 2)(kg in a m^3 mixture)', 'number', 'Blast Furnace Slag.', unit='kg/m³'),
    Field('Fly Ash (component 3)(kg in a m^3 mixture)', 'number', 'Fly Ash.', unit='kg/m³'),
    Field('Water  (component 4)(kg in a m^3 mixture)', 'number', 'Water.', unit='kg/m³'),
    Field('Superplasticizer (component 5)(kg in a m^3 mixture)', 'number', 'Superplasticizer.', unit='kg/m³'),
    Field('Coarse Aggregate  (component 6)(kg in a m^3 mixture)', 'number', 'Coarse Aggregate.', unit='kg/m³'),
    Field('Fine Aggregate (component 7)(kg in a m^3 mixture)', 'number', 'Fine Aggregate.', unit='kg/m³'),
    Field('Age (day)', 'integer', 'Age.', unit='days'),
    Field('Concrete compressive strength(MPa, megapascals) ', 'number', 'Concrete compressive strength.', unit='MPa'),
)

DATASET = DatasetDefinition(
    dataset_id='concrete-compressive-strength-uci-165',
    version='1.0.0',
    title='Concrete Compressive Strength',
    description='I-Cheng Yeh compiled laboratory concrete strength measurements across mixtures and curing ages.',
    homepage='https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Yeh (1998), Modeling of strength of high-performance concrete using artificial neural networks. UCI dataset DOI 10.24432/C5PK67',
    download_description='UCI accession 165 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/165/concrete+compressive+strength.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/165/concrete+compressive+strength.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One concrete mixture and curing age with a measured strength.',
            fields=FIELDS,
            expected_rows=1030,
            archive_member='Concrete_Data.xls',
        ),
    ),
    notes=(
        'The strength column is a measured response. Repeated mixtures and ages are retained.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_excel(
            _member(paths[spec.source_file], spec.archive_member), sheet_name='Sheet1',
            skiprows=0, nrows=None,
            engine='calamine', dtype=object, keep_default_na=False,
        )
        tables[spec.name] = frame
    return tables
