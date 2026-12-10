"""Build the documented source release from its public publisher file."""

from io import BytesIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    return BytesIO(data)


LAUFKONT_CODES = {
    1: 'no checking account',
    2: 'balance below 0 DM',
    3: 'balance from 0 to below 200 DM',
    4: 'balance at least 200 DM or salary for at least one year',
}

MORAL_CODES = {
    0: 'prior repayment delay',
    1: 'critical account or other credit elsewhere',
    2: 'no prior credit or all credit repaid on time',
    3: 'existing credit paid on time to date',
    4: 'all credit with this bank repaid on time',
}

SPARKONT_CODES = {
    1: 'unknown or no savings account',
    2: 'below 100 DM',
    3: '100 to below 500 DM',
    4: '500 to below 1000 DM',
    5: 'at least 1000 DM',
}

BESZEIT_CODES = {
    1: 'unemployed',
    2: 'below 1 year',
    3: '1 to below 4 years',
    4: '4 to below 7 years',
    5: 'at least 7 years',
}

RATE_CODES = {
    1: 'at least 35%',
    2: '25% to below 35%',
    3: '20% to below 25%',
    4: 'below 20%',
}

FAMGES_CODES = {
    1: 'male, divorced or separated',
    2: 'female non-single or male single',
    3: 'male, married or widowed',
    4: 'female, single',
}

WOHNZEIT_CODES = {
    1: 'below 1 year',
    2: '1 to below 4 years',
    3: '4 to below 7 years',
    4: 'at least 7 years',
}

VERM_CODES = {
    1: 'unknown or no property',
    2: 'car or other property',
    3: 'building-society savings agreement or life insurance',
    4: 'real estate',
}

BISHKRED_CODES = {
    1: 'one',
    2: 'two or three',
    3: 'four or five',
    4: 'six or more',
}

BERUF_CODES = {
    1: 'unemployed or unskilled non-resident',
    2: 'unskilled resident',
    3: 'skilled employee or official',
    4: 'manager, self-employed or highly qualified employee',
}

FIELDS = (
    Field('laufkont', 'integer', 'Checking account status at the lending bank.', codes=LAUFKONT_CODES),
    Field('laufzeit', 'integer', 'Duration of the credit contract.', unit='months'),
    Field('moral', 'integer', 'Payment performance on prior or concurrent credit contracts.', codes=MORAL_CODES),
    Field(
        'verw',
        'integer',
        'Purpose of the credit. 0 other, 1 new car, 2 used car, 3 furniture or equipment, '
        '4 radio or television, 5 domestic appliances, 6 repairs, 7 education, 8 vacation, '
        '9 retraining, 10 business.',
    ),
    Field('hoehe', 'integer', 'Published credit amount after an undisclosed monotone transformation.', unit='DM'),
    Field('sparkont', 'integer', 'Savings balance bracket in Deutsche Mark (DM).', codes=SPARKONT_CODES),
    Field('beszeit', 'integer', 'Employment duration with the current employer, grouped in years.', codes=BESZEIT_CODES),
    Field('rate', 'integer', 'Installments as a percentage of disposable income, recorded in grouped bands.', codes=RATE_CODES),
    Field(
        'famges',
        'integer',
        'Combined personal status and sex code. Code 2 does not distinguish the two groups.',
        codes=FAMGES_CODES,
    ),
    Field(
        'buerge',
        'integer',
        'Other debtor or guarantor on the contract.',
        codes={1: 'none', 2: 'co-applicant', 3: 'guarantor'},
    ),
    Field('wohnzeit', 'integer', 'Time at the current residence, grouped in years.', codes=WOHNZEIT_CODES),
    Field('verm', 'integer', 'Most valuable type of property recorded.', codes=VERM_CODES),
    Field('alter', 'integer', 'Debtor age.', unit='years'),
    Field(
        'weitkred',
        'integer',
        'Other installment plans outside the lending bank.',
        codes={1: 'bank', 2: 'stores', 3: 'none'},
    ),
    Field(
        'wohn',
        'integer',
        'Debtor housing status.',
        codes={1: 'free housing', 2: 'rented', 3: 'owned'},
    ),
    Field(
        'bishkred',
        'integer',
        'Count bracket for credit contracts at this bank, including the current contract.',
        codes=BISHKRED_CODES,
    ),
    Field('beruf', 'integer', 'Occupation and qualification category.', codes=BERUF_CODES),
    Field(
        'pers',
        'integer',
        'Number of persons who depend financially on the debtor, recorded as a bracket.',
        codes={1: 'three or more', 2: 'zero to two'},
    ),
    Field('telef', 'integer', 'Whether the debtor has a landline registered in their name.', codes={1: 'no', 2: 'yes'}),
    Field('gastarb', 'integer', 'Whether the debtor is recorded as a foreign worker.', codes={1: 'yes', 2: 'no'}),
    Field(
        'kredit',
        'integer',
        'Observed credit contract performance used for stratified sampling.',
        codes={0: 'bad credit', 1: 'good credit'},
    ),
)

DATASET = DatasetDefinition(
    dataset_id='south-german-credit-uci-573',
    version='1.0.0',
    title='South German Credit',
    description='The corrected release describes actual South German credit contracts from 1973–1975, with bad credits oversampled.',
    homepage='https://archive.ics.uci.edu/dataset/573/south+german+credit+update',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Grömping (2019), South German Credit Data: Correcting a Widely Used Data Set. UCI dataset DOI 10.24432/C5QG88',
    download_description='UCI accession 573 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/573/south+german+credit+update.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/573/south+german+credit+update.zip'),
    ),
    tables=(
        TableSpec(
            name='loans',
            source_file='source.zip',
            description='One credit contract in the corrected South German release.',
            fields=FIELDS,
            expected_rows=1000,
            archive_member='SouthGermanCredit.asc',
        ),
    ),
    notes=(
        'The revised release includes 1,000 contracts sampled by observed credit performance (300 bad and 700 good).',
        'The field dictionary follows the corrected codetable.txt, including the joint famges categories.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_csv(
            _member(paths[spec.source_file], spec.archive_member), sep=r"\s+", encoding=spec.encoding,
            header=0, names=None, skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
