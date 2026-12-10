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
    Field('ID', 'integer', 'Client identifier in the public workbook.'),
    Field('LIMIT_BAL', 'integer', 'Credit limit including individual and supplementary family credit.', unit='NTD'),
    Field('SEX', 'integer', 'Sex as coded by the publisher.', codes={1: 'male', 2: 'female'}),
    Field(
        'EDUCATION',
        'integer',
        'Education category. The UCI codebook assigns meanings to codes 1 through 4.',
        codes={
            0: 'undocumented code',
            1: 'graduate school',
            2: 'university',
            3: 'high school',
            4: 'other',
            5: 'undocumented code',
            6: 'undocumented code',
        },
    ),
    Field(
        'MARRIAGE',
        'integer',
        'Marital status category.',
        codes={0: 'undocumented code', 1: 'married', 2: 'single', 3: 'other'},
    ),
    Field('AGE', 'integer', 'Client age.', unit='years'),
    Field('PAY_0', 'integer', 'Repayment status in September 2005.'),
    Field('PAY_2', 'integer', 'Repayment status in August 2005.'),
    Field('PAY_3', 'integer', 'Repayment status in July 2005.'),
    Field('PAY_4', 'integer', 'Repayment status in June 2005.'),
    Field('PAY_5', 'integer', 'Repayment status in May 2005.'),
    Field('PAY_6', 'integer', 'Repayment status in April 2005.'),
    Field('BILL_AMT1', 'integer', 'Amount on the September 2005 bill statement.', unit='NTD'),
    Field('BILL_AMT2', 'integer', 'Amount on the August 2005 bill statement.', unit='NTD'),
    Field('BILL_AMT3', 'integer', 'Amount on the July 2005 bill statement.', unit='NTD'),
    Field('BILL_AMT4', 'integer', 'Amount on the June 2005 bill statement.', unit='NTD'),
    Field('BILL_AMT5', 'integer', 'Amount on the May 2005 bill statement.', unit='NTD'),
    Field('BILL_AMT6', 'integer', 'Amount on the April 2005 bill statement.', unit='NTD'),
    Field('PAY_AMT1', 'integer', 'Amount paid in September 2005.', unit='NTD'),
    Field('PAY_AMT2', 'integer', 'Amount paid in August 2005.', unit='NTD'),
    Field('PAY_AMT3', 'integer', 'Amount paid in July 2005.', unit='NTD'),
    Field('PAY_AMT4', 'integer', 'Amount paid in June 2005.', unit='NTD'),
    Field('PAY_AMT5', 'integer', 'Amount paid in May 2005.', unit='NTD'),
    Field('PAY_AMT6', 'integer', 'Amount paid in April 2005.', unit='NTD'),
    Field(
        'default payment next month',
        'integer',
        'Whether the client defaulted the following month (October 2005).',
        codes={0: 'no default', 1: 'default'},
    ),
)

DATASET = DatasetDefinition(
    dataset_id='credit-card-default-uci-350',
    version='1.0.0',
    title='Default of Credit Card Clients',
    description='The data record credit-card clients in Taiwan and their billing and payment histories in 2005.',
    homepage='https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Yeh and Lien (2009), The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. UCI dataset DOI 10.24432/C55S3H',
    download_description='UCI accession 350 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip'),
    ),
    tables=(
        TableSpec(
            name='accounts',
            source_file='source.zip',
            description='One credit-card client.',
            fields=FIELDS,
            expected_rows=30000,
            archive_member='default of credit card clients.xls',
        ),
    ),
    notes=(
        'Repayment status, bill statement amounts and payment amounts each cover April through September 2005. The default indicator is for the following month.',
        'For each PAY field, -1 indicates timely payment, 1 through 8 indicate months overdue, and 9 indicates at least nine months overdue.',
        'The UCI codebook leaves payment status -2 and 0, education 0, 5 and 6, and marital status 0 undocumented. Those codes are retained.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_excel(
            _member(paths[spec.source_file], spec.archive_member), sheet_name='Data',
            skiprows=1, nrows=None,
            engine='calamine', dtype=object, keep_default_na=False,
        )
        tables[spec.name] = frame
    return tables
