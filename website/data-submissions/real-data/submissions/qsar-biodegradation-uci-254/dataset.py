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
    Field('SpMax_L', 'number', 'Leading eigenvalue from Laplace matrix.'),
    Field('J_Dz(e)', 'number', 'Balaban-like index from Barysz matrix weighted by Sanderson electronegativity.'),
    Field('nHM', 'integer', 'Number of heavy atoms.'),
    Field('F01[N-N]', 'integer', 'Frequency of N-N at topological distance 1.'),
    Field('F04[C-N]', 'integer', 'Frequency of C-N at topological distance 4.'),
    Field('NssssC', 'integer', 'Number of atoms of type ssssC.'),
    Field('nCb-', 'integer', 'Number of substituted benzene C(sp2).'),
    Field('C%', 'number', 'Percentage of C atoms.'),
    Field('nCp', 'integer', 'Number of terminal primary C(sp3).'),
    Field('nO', 'integer', 'Number of oxygen atoms.'),
    Field('F03[C-N]', 'integer', 'Frequency of C-N at topological distance 3.'),
    Field('SdssC', 'number', 'Sum of dssC E-states.'),
    Field('HyWi_B(m)', 'number', 'Hyper-Wiener-like index (log function) from Burden matrix weighted by mass.'),
    Field('LOC', 'number', 'Lopping centric index.'),
    Field('SM6_L', 'number', 'Spectral moment of order 6 from Laplace matrix.'),
    Field('F03[C-O]', 'integer', 'Frequency of C - O at topological distance 3.'),
    Field('Me', 'number', 'Mean atomic Sanderson electronegativity (scaled on Carbon atom).'),
    Field('Mi', 'number', 'Mean first ionization potential (scaled on Carbon atom).'),
    Field('nN-N', 'integer', 'Number of N hydrazines.'),
    Field('nArNO2', 'integer', 'Number of nitro groups (aromatic).'),
    Field('nCRX3', 'integer', 'Number of CRX3.'),
    Field('SpPosA_B(p)', 'number', 'Normalized spectral positive sum from Burden matrix weighted by polarizability.'),
    Field('nCIR', 'integer', 'Number of circuits.'),
    Field('B01[C-Br]', 'integer', 'Presence/absence of C - Br at topological distance 1.'),
    Field('B03[C-Cl]', 'integer', 'Presence/absence of C - Cl at topological distance 3.'),
    Field('N-073', 'integer', 'Ar2NH / Ar3N / Ar2N-Al / R..N..R.'),
    Field('SpMax_A', 'number', 'Leading eigenvalue from adjacency matrix (Lovasz-Pelikan index).'),
    Field('Psi_i_1d', 'number', 'Intrinsic state pseudoconnectivity index - type 1d.'),
    Field('B04[C-Br]', 'integer', 'Presence/absence of C - Br at topological distance 4.'),
    Field('SdO', 'number', 'Sum of dO E-states.'),
    Field('TI2_L', 'number', 'Second Mohar index from Laplace matrix.'),
    Field('nCrt', 'integer', 'Number of ring tertiary C(sp3).'),
    Field('C-026', 'integer', 'R--CX--R.'),
    Field('F02[C-N]', 'integer', 'Frequency of C - N at topological distance 2.'),
    Field('nHDon', 'integer', 'Number of donor atoms for H-bonds (N and O).'),
    Field('SpMax_B(m)', 'number', 'Leading eigenvalue from Burden matrix weighted by mass.'),
    Field('Psi_i_A', 'number', 'Intrinsic state pseudoconnectivity index - type S average.'),
    Field('nN', 'integer', 'Number of Nitrogen atoms.'),
    Field('SM6_B(m)', 'number', 'Spectral moment of order 6 from Burden matrix weighted by mass.'),
    Field('nArCOOR', 'integer', 'Number of esters (aromatic).'),
    Field('nX', 'integer', 'Number of halogen atoms.'),
    Field('class', 'string', 'Experimentally determined ready-biodegradability (RB or NRB).', codes={'RB': 'ready biodegradable', 'NRB': 'not ready biodegradable'}),
)

DATASET = DatasetDefinition(
    dataset_id='qsar-biodegradation-uci-254',
    version='1.0.0',
    title='QSAR biodegradation',
    description='The author release pairs molecular descriptors with experimentally established ready-biodegradability classes.',
    homepage='https://archive.ics.uci.edu/dataset/254/qsar+biodegradation',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Mansouri et al. (2013), Quantitative Structure–Activity Relationship Models for Ready Biodegradability of Chemicals. UCI dataset DOI 10.24432/C5H60M',
    download_description='UCI accession 254 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/254/qsar+biodegradation.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/254/qsar+biodegradation.zip'),
    ),
    tables=(
        TableSpec(
            name='chemicals',
            source_file='source.zip',
            description='One chemical with a reported ready-biodegradability class.',
            fields=FIELDS,
            expected_rows=1055,
            archive_member='biodeg.csv',
            delimiter=';',
        ),
    ),
    notes=(
        'The source file does not include chemical IDs or independent test dates. Experimental classes are retained as published.',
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
