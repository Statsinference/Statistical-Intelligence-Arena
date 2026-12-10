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
    Field('MouseID', 'string', 'Release identifier consisting of a mouse token and a measurement index separated by an underscore.'),
    Field('DYRK1A_N', 'number', 'Measured cortical nuclear expression of protein marker DYRK1A.', nullable=True, missing_values=('',)),
    Field('ITSN1_N', 'number', 'Measured cortical nuclear expression of protein marker ITSN1.', nullable=True, missing_values=('',)),
    Field('BDNF_N', 'number', 'Measured cortical nuclear expression of protein marker BDNF.', nullable=True, missing_values=('',)),
    Field('NR1_N', 'number', 'Measured cortical nuclear expression of protein marker NR1.', nullable=True, missing_values=('',)),
    Field('NR2A_N', 'number', 'Measured cortical nuclear expression of protein marker NR2A.', nullable=True, missing_values=('',)),
    Field('pAKT_N', 'number', 'Measured cortical nuclear expression of protein marker pAKT.', nullable=True, missing_values=('',)),
    Field('pBRAF_N', 'number', 'Measured cortical nuclear expression of protein marker pBRAF.', nullable=True, missing_values=('',)),
    Field('pCAMKII_N', 'number', 'Measured cortical nuclear expression of protein marker pCAMKII.', nullable=True, missing_values=('',)),
    Field('pCREB_N', 'number', 'Measured cortical nuclear expression of protein marker pCREB.', nullable=True, missing_values=('',)),
    Field('pELK_N', 'number', 'Measured cortical nuclear expression of protein marker pELK.', nullable=True, missing_values=('',)),
    Field('pERK_N', 'number', 'Measured cortical nuclear expression of protein marker pERK.', nullable=True, missing_values=('',)),
    Field('pJNK_N', 'number', 'Measured cortical nuclear expression of protein marker pJNK.', nullable=True, missing_values=('',)),
    Field('PKCA_N', 'number', 'Measured cortical nuclear expression of protein marker PKCA.', nullable=True, missing_values=('',)),
    Field('pMEK_N', 'number', 'Measured cortical nuclear expression of protein marker pMEK.', nullable=True, missing_values=('',)),
    Field('pNR1_N', 'number', 'Measured cortical nuclear expression of protein marker pNR1.', nullable=True, missing_values=('',)),
    Field('pNR2A_N', 'number', 'Measured cortical nuclear expression of protein marker pNR2A.', nullable=True, missing_values=('',)),
    Field('pNR2B_N', 'number', 'Measured cortical nuclear expression of protein marker pNR2B.', nullable=True, missing_values=('',)),
    Field('pPKCAB_N', 'number', 'Measured cortical nuclear expression of protein marker pPKCAB.', nullable=True, missing_values=('',)),
    Field('pRSK_N', 'number', 'Measured cortical nuclear expression of protein marker pRSK.', nullable=True, missing_values=('',)),
    Field('AKT_N', 'number', 'Measured cortical nuclear expression of protein marker AKT.', nullable=True, missing_values=('',)),
    Field('BRAF_N', 'number', 'Measured cortical nuclear expression of protein marker BRAF.', nullable=True, missing_values=('',)),
    Field('CAMKII_N', 'number', 'Measured cortical nuclear expression of protein marker CAMKII.', nullable=True, missing_values=('',)),
    Field('CREB_N', 'number', 'Measured cortical nuclear expression of protein marker CREB.', nullable=True, missing_values=('',)),
    Field('ELK_N', 'number', 'Measured cortical nuclear expression of protein marker ELK.', nullable=True, missing_values=('',)),
    Field('ERK_N', 'number', 'Measured cortical nuclear expression of protein marker ERK.', nullable=True, missing_values=('',)),
    Field('GSK3B_N', 'number', 'Measured cortical nuclear expression of protein marker GSK3B.', nullable=True, missing_values=('',)),
    Field('JNK_N', 'number', 'Measured cortical nuclear expression of protein marker JNK.', nullable=True, missing_values=('',)),
    Field('MEK_N', 'number', 'Measured cortical nuclear expression of protein marker MEK.', nullable=True, missing_values=('',)),
    Field('TRKA_N', 'number', 'Measured cortical nuclear expression of protein marker TRKA.', nullable=True, missing_values=('',)),
    Field('RSK_N', 'number', 'Measured cortical nuclear expression of protein marker RSK.', nullable=True, missing_values=('',)),
    Field('APP_N', 'number', 'Measured cortical nuclear expression of protein marker APP.', nullable=True, missing_values=('',)),
    Field('Bcatenin_N', 'number', 'Measured cortical nuclear expression of protein marker Bcatenin.', nullable=True, missing_values=('',)),
    Field('SOD1_N', 'number', 'Measured cortical nuclear expression of protein marker SOD1.', nullable=True, missing_values=('',)),
    Field('MTOR_N', 'number', 'Measured cortical nuclear expression of protein marker MTOR.', nullable=True, missing_values=('',)),
    Field('P38_N', 'number', 'Measured cortical nuclear expression of protein marker P38.', nullable=True, missing_values=('',)),
    Field('pMTOR_N', 'number', 'Measured cortical nuclear expression of protein marker pMTOR.', nullable=True, missing_values=('',)),
    Field('DSCR1_N', 'number', 'Measured cortical nuclear expression of protein marker DSCR1.', nullable=True, missing_values=('',)),
    Field('AMPKA_N', 'number', 'Measured cortical nuclear expression of protein marker AMPKA.', nullable=True, missing_values=('',)),
    Field('NR2B_N', 'number', 'Measured cortical nuclear expression of protein marker NR2B.', nullable=True, missing_values=('',)),
    Field('pNUMB_N', 'number', 'Measured cortical nuclear expression of protein marker pNUMB.', nullable=True, missing_values=('',)),
    Field('RAPTOR_N', 'number', 'Measured cortical nuclear expression of protein marker RAPTOR.', nullable=True, missing_values=('',)),
    Field('TIAM1_N', 'number', 'Measured cortical nuclear expression of protein marker TIAM1.', nullable=True, missing_values=('',)),
    Field('pP70S6_N', 'number', 'Measured cortical nuclear expression of protein marker pP70S6.', nullable=True, missing_values=('',)),
    Field('NUMB_N', 'number', 'Measured cortical nuclear expression of protein marker NUMB.'),
    Field('P70S6_N', 'number', 'Measured cortical nuclear expression of protein marker P70S6.'),
    Field('pGSK3B_N', 'number', 'Measured cortical nuclear expression of protein marker pGSK3B.'),
    Field('pPKCG_N', 'number', 'Measured cortical nuclear expression of protein marker pPKCG.'),
    Field('CDK5_N', 'number', 'Measured cortical nuclear expression of protein marker CDK5.'),
    Field('S6_N', 'number', 'Measured cortical nuclear expression of protein marker S6.'),
    Field('ADARB1_N', 'number', 'Measured cortical nuclear expression of protein marker ADARB1.'),
    Field('AcetylH3K9_N', 'number', 'Measured cortical nuclear expression of protein marker AcetylH3K9.'),
    Field('RRP1_N', 'number', 'Measured cortical nuclear expression of protein marker RRP1.'),
    Field('BAX_N', 'number', 'Measured cortical nuclear expression of protein marker BAX.'),
    Field('ARC_N', 'number', 'Measured cortical nuclear expression of protein marker ARC.'),
    Field('ERBB4_N', 'number', 'Measured cortical nuclear expression of protein marker ERBB4.'),
    Field('nNOS_N', 'number', 'Measured cortical nuclear expression of protein marker nNOS.'),
    Field('Tau_N', 'number', 'Measured cortical nuclear expression of protein marker Tau.'),
    Field('GFAP_N', 'number', 'Measured cortical nuclear expression of protein marker GFAP.'),
    Field('GluR3_N', 'number', 'Measured cortical nuclear expression of protein marker GluR3.'),
    Field('GluR4_N', 'number', 'Measured cortical nuclear expression of protein marker GluR4.'),
    Field('IL1B_N', 'number', 'Measured cortical nuclear expression of protein marker IL1B.'),
    Field('P3525_N', 'number', 'Measured cortical nuclear expression of protein marker P3525.'),
    Field('pCASP9_N', 'number', 'Measured cortical nuclear expression of protein marker pCASP9.'),
    Field('PSD95_N', 'number', 'Measured cortical nuclear expression of protein marker PSD95.'),
    Field('SNCA_N', 'number', 'Measured cortical nuclear expression of protein marker SNCA.'),
    Field('Ubiquitin_N', 'number', 'Measured cortical nuclear expression of protein marker Ubiquitin.'),
    Field('pGSK3B_Tyr216_N', 'number', 'Measured cortical nuclear expression of protein marker pGSK3B_Tyr216.'),
    Field('SHH_N', 'number', 'Measured cortical nuclear expression of protein marker SHH.'),
    Field('BAD_N', 'number', 'Measured cortical nuclear expression of protein marker BAD.', nullable=True, missing_values=('',)),
    Field('BCL2_N', 'number', 'Measured cortical nuclear expression of protein marker BCL2.', nullable=True, missing_values=('',)),
    Field('pS6_N', 'number', 'Measured cortical nuclear expression of protein marker pS6.'),
    Field('pCFOS_N', 'number', 'Measured cortical nuclear expression of protein marker pCFOS.', nullable=True, missing_values=('',)),
    Field('SYP_N', 'number', 'Measured cortical nuclear expression of protein marker SYP.'),
    Field('H3AcK18_N', 'number', 'Measured cortical nuclear expression of protein marker H3AcK18.', nullable=True, missing_values=('',)),
    Field('EGR1_N', 'number', 'Measured cortical nuclear expression of protein marker EGR1.', nullable=True, missing_values=('',)),
    Field('H3MeK4_N', 'number', 'Measured cortical nuclear expression of protein marker H3MeK4.', nullable=True, missing_values=('',)),
    Field('CaNA_N', 'number', 'Measured cortical nuclear expression of protein marker CaNA.'),
    Field('Genotype', 'string', 'Experimental mouse genotype.', codes={'Control': 'Control', 'Ts65Dn': 'Ts65Dn trisomic mouse'}),
    Field('Treatment', 'string', 'Study injection group.', codes={'Memantine': 'Memantine', 'Saline': 'Saline'}),
    Field('Behavior', 'string', 'Order of context exposure and shock in the learning protocol.', codes={'C/S': 'Context then shock', 'S/C': 'Shock then context'}),
    Field('class', 'string', 'Combined study group: c/t for control/trisomy, CS/SC for context–shock/shock–context, and m/s for memantine/saline.'),
)

DATASET = DatasetDefinition(
    dataset_id='mice-protein-expression-uci-342',
    version='1.0.0',
    title='Mice Protein Expression',
    description='The study measured cortical nuclear protein expression in control and Down syndrome mice under different treatment and behavioral conditions.',
    homepage='https://archive.ics.uci.edu/dataset/342/mice+protein+expression',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Higuera, Gardiner and Cios (2015), Self-organizing feature maps identify proteins critical to learning in a mouse model of Down syndrome. UCI dataset DOI 10.24432/C50S3Z',
    download_description='UCI accession 342 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/342/mice+protein+expression.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/342/mice+protein+expression.zip'),
    ),
    tables=(
        TableSpec(
            name='measurements',
            source_file='source.zip',
            description='One protein measurement replicate from a mouse’s cortical nuclear fraction.',
            fields=FIELDS,
            expected_rows=1080,
            archive_member='Data_Cortex_Nuclear.xls',
        ),
    ),
    notes=(
        'Each of 72 mice contributes 15 measurements. The mouse is the biological unit for the genotype, treatment and behavioral groups.',
        'Measurements from one mouse repeat across rows. The protein panel has missing measurements which stay missing.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_excel(
            _member(paths[spec.source_file], spec.archive_member), sheet_name='Hoja1',
            skiprows=0, nrows=None,
            engine='calamine', dtype=object, keep_default_na=False,
        )
        tables[spec.name] = frame
    return tables
