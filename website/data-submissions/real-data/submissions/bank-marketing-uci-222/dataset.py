"""Build the documented source release from its public publisher file."""

from io import BytesIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    first, separator, inner_member = member.partition("::")
    with ZipFile(path) as archive:
        data = archive.read(first)
    if separator:
        with ZipFile(BytesIO(data)) as archive:
            data = archive.read(inner_member)
    return BytesIO(data)


BANK_FULL_FIELDS = (
    Field('age', 'integer', 'Client age in years.', unit='years'),
    Field(
        'job',
        'string',
        'Client occupation category. The release uses unknown for an unspecified category.',
    ),
    Field('marital', 'string', 'Marital status. The source groups divorced and widowed under divorced.'),
    Field('education', 'string', 'Client education category (primary, secondary, tertiary or unknown).'),
    Field('default', 'string', 'Whether the client has credit in default (yes or no).'),
    Field('balance', 'integer', 'Average annual account balance.', unit='euros'),
    Field('housing', 'string', 'Whether the client has a housing loan (yes or no).'),
    Field('loan', 'string', 'Whether the client has a personal loan (yes or no).'),
    Field('contact', 'string', 'Communication channel of the last contact (cellular, telephone or unknown).'),
    Field('day', 'integer', 'Day of the month of the last contact in the current campaign.'),
    Field('month', 'string', 'Calendar month of the last contact in the current campaign.'),
    Field('duration', 'integer', 'Length of the last contact. The final duration is observed after the call.', unit='seconds'),
    Field(
        'campaign',
        'integer',
        'Number of contacts for this client in the current campaign, including the last contact.',
    ),
    Field(
        'pdays',
        'integer',
        'Days since the last contact in a prior campaign. The code -1 indicates no prior contact.',
        unit='days',
    ),
    Field('previous', 'integer', 'Number of contacts for this client before the current campaign.'),
    Field(
        'poutcome',
        'string',
        'Outcome of the previous marketing campaign (failure, other, success or unknown).',
    ),
    Field(
        'y',
        'string',
        'Whether the client subscribed to a term deposit.',
        codes={'no': 'did not subscribe', 'yes': 'subscribed'},
    ),
)

BANK_ADDITIONAL_FULL_FIELDS = (
    Field('age', 'integer', 'Client age in years.', unit='years'),
    Field(
        'job',
        'string',
        'Client occupation category. The release uses unknown for an unspecified category.',
    ),
    Field('marital', 'string', 'Marital status. Divorced includes widowed. Unknown is a source code.'),
    Field('education', 'string', 'Client education category as coded in bank-additional-names.txt.'),
    Field('default', 'string', 'Whether the client has credit in default (yes, no or unknown).'),
    Field('housing', 'string', 'Whether the client has a housing loan (yes, no or unknown).'),
    Field('loan', 'string', 'Whether the client has a personal loan (yes, no or unknown).'),
    Field('contact', 'string', 'Communication channel of the last contact (cellular or telephone).'),
    Field('month', 'string', 'Calendar month of the last contact in the current campaign.'),
    Field('day_of_week', 'string', 'Weekday of the last contact in the current campaign.'),
    Field('duration', 'integer', 'Length of the last contact. The final duration is observed after the call.', unit='seconds'),
    Field(
        'campaign',
        'integer',
        'Number of contacts for this client in the current campaign, including the last contact.',
    ),
    Field(
        'pdays',
        'integer',
        'Days since the last contact in a prior campaign. The code 999 indicates no prior contact.',
        unit='days',
    ),
    Field('previous', 'integer', 'Number of contacts for this client before the current campaign.'),
    Field('poutcome', 'string', 'Outcome of the previous marketing campaign (failure, nonexistent or success).'),
    Field('emp.var.rate', 'number', 'National employment variation rate (quarterly indicator).'),
    Field('cons.price.idx', 'number', 'National consumer price index (monthly indicator).'),
    Field('cons.conf.idx', 'number', 'National consumer confidence index (monthly indicator).'),
    Field('euribor3m', 'number', 'Three-month Euribor rate (daily indicator).'),
    Field('nr.employed', 'number', 'National number of employees (quarterly indicator).'),
    Field(
        'y',
        'string',
        'Whether the client subscribed to a term deposit.',
        codes={'no': 'did not subscribe', 'yes': 'subscribed'},
    ),
)

DATASET = DatasetDefinition(
    dataset_id='bank-marketing-uci-222',
    version='1.0.0',
    title='Bank Marketing',
    description='A Portuguese bank collected records of telephone marketing campaigns for term deposits.',
    homepage='https://archive.ics.uci.edu/dataset/222/bank+marketing',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation=(
        'Moro, Laureano and Cortez (2011), Using Data Mining for Bank Direct Marketing. '
        'Moro, Cortez and Rita (2014), A Data-Driven Approach to Predict the Success of Bank Telemarketing. '
        'UCI dataset DOI 10.24432/C5K306'
    ),
    download_description='UCI accession 222 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/222/bank+marketing.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/222/bank+marketing.zip'),
    ),
    tables=(
        TableSpec(
            name='bank_full',
            source_file='source.zip',
            description='One banking campaign contact record in this provider file.',
            fields=BANK_FULL_FIELDS,
            expected_rows=45211,
            archive_member='bank.zip::bank-full.csv',
            delimiter=';',
        ),
        TableSpec(
            name='bank_sample',
            source_file='source.zip',
            description='One banking campaign contact record in this provider file.',
            fields=BANK_FULL_FIELDS,
            expected_rows=4521,
            archive_member='bank.zip::bank.csv',
            delimiter=';',
        ),
        TableSpec(
            name='bank_additional_full',
            source_file='source.zip',
            description='One banking campaign contact record in this provider file.',
            fields=BANK_ADDITIONAL_FULL_FIELDS,
            expected_rows=41188,
            archive_member='bank-additional.zip::bank-additional/bank-additional-full.csv',
            delimiter=';',
        ),
        TableSpec(
            name='bank_additional_sample',
            source_file='source.zip',
            description='One banking campaign contact record in this provider file.',
            fields=BANK_ADDITIONAL_FULL_FIELDS,
            expected_rows=4119,
            archive_member='bank-additional.zip::bank-additional/bank-additional.csv',
            delimiter=';',
        ),
    ),
    notes=(
        'Each sample belongs to its corresponding full release. The archives use different features and prior-contact codes.',
        'Both full files are ordered by date from May 2008 through November 2010. The release supplies no customer key.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in DATASET.tables:
        frame = pd.read_csv(
            _member(paths[spec.source_file], spec.archive_member), sep=spec.delimiter, encoding=spec.encoding,
            header=0, names=None, skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
