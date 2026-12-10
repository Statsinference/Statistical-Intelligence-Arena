"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

FIELDS = (
    Field('Call  Failure', 'integer', 'Number of failed calls in the nine-month observation window.'),
    Field(
        'Complains',
        'integer',
        'Whether the customer made a complaint.',
        codes={0: 'no complaint', 1: 'complaint'},
    ),
    Field('Subscription  Length', 'integer', 'Total duration of the customer’s subscription.', unit='months'),
    Field(
        'Charge  Amount',
        'integer',
        'Ordinal charge band. The source describes 0 as the lowest band and 9 as the highest documented band. The CSV also contains undocumented code 10.',
    ),
    Field('Seconds of Use', 'integer', 'Total call duration in the nine-month observation window.', unit='seconds'),
    Field('Frequency of use', 'integer', 'Total number of calls in the nine-month observation window.'),
    Field('Frequency of SMS', 'integer', 'Total number of text messages in the nine-month observation window.'),
    Field('Distinct Called Numbers', 'integer', 'Number of distinct called numbers in the nine-month observation window.'),
    Field(
        'Age Group',
        'integer',
        'Ordinal age group, from 1 (youngest) through 5 (oldest). The source gives no group boundaries.',
    ),
    Field(
        'Tariff Plan',
        'integer',
        'Customer tariff type.',
        codes={1: 'pay as you go', 2: 'contractual'},
    ),
    Field('Status', 'integer', 'Activity status from the first nine months.', codes={1: 'active', 2: 'non-active'}),
    Field(
        'Age',
        'integer',
        'Age label supplied in the CSV (15, 25, 30, 45 or 55). Each label corresponds one-to-one to an Age Group in this file.',
    ),
    Field(
        'Customer Value',
        'number',
        'Derived customer value supplied by the publisher. The calculation is not specified.',
    ),
    Field(
        'Churn',
        'integer',
        'Churn state observed at the end of month 12.',
        codes={0: 'did not churn', 1: 'churned'},
    ),
)

DATASET = DatasetDefinition(
    dataset_id='iranian-churn-uci-563',
    version='1.0.0',
    title='Iranian Churn',
    description='The release sampled subscribers from an Iranian telecommunications company database during a 12-month period.',
    homepage='https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Iranian Churn dataset documentation. UCI dataset DOI 10.24432/C5JW3Z',
    download_description='UCI accession 563 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/563/iranian+churn+dataset.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/563/iranian+churn+dataset.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One subscriber in a telecom customer sample.',
            fields=FIELDS,
            expected_rows=3150,
            archive_member='Customer Churn.csv',
        ),
    ),
    notes=(
        'Predictor data are summarized over the first nine months. Churn is measured at the end of month 12 after a three-month planning gap.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
