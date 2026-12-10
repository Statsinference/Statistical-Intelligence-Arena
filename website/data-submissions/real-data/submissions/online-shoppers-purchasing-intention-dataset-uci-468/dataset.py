"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

FIELDS = (
    Field('Administrative', 'integer', 'Number of administrative pages visited during the session.'),
    Field('Administrative_Duration', 'number', 'Total time on account management pages.', unit='seconds'),
    Field('Informational', 'integer', 'Number of informational pages visited during the session.'),
    Field('Informational_Duration', 'number', 'Total time on site information pages.', unit='seconds'),
    Field('ProductRelated', 'integer', 'Number of product-related pages visited during the session.'),
    Field('ProductRelated_Duration', 'number', 'Total time on product-related pages.', unit='seconds'),
    Field(
        'BounceRates',
        'number',
        'Average bounce rate of visited pages. A landing page bounce is a visit that ends without another analytics request.',
    ),
    Field(
        'ExitRates',
        'number',
        'Average exit rate of visited pages. A page’s exit rate is the share of its views that end the session.',
    ),
    Field(
        'PageValues',
        'number',
        'Average Google Analytics page value for visited pages, derived from pages viewed before transactions.',
    ),
    Field(
        'SpecialDay',
        'number',
        'Score for the visit date’s proximity to a commercially relevant occasion (0 outside the window, up to 1 near the occasion).',
    ),
    Field('Month', 'string', 'Calendar month of the visit, using the original source labels.'),
    Field('OperatingSystems', 'integer', 'Operating system category. The publisher supplies no integer-to-name mapping.'),
    Field('Browser', 'integer', 'Browser category. The publisher supplies no integer-to-name mapping.'),
    Field('Region', 'integer', 'Visitor region category. The publisher supplies no integer-to-region mapping.'),
    Field('TrafficType', 'integer', 'Traffic source category. The publisher supplies no integer-to-source mapping.'),
    Field(
        'VisitorType',
        'string',
        'New, returning or other visitor category.',
        codes={'New_Visitor': 'new visitor', 'Returning_Visitor': 'returning visitor', 'Other': 'other visitor type'},
    ),
    Field(
        'Weekend',
        'string',
        'Whether the visit took place on a weekend.',
        codes={'FALSE': 'weekday', 'TRUE': 'weekend'},
    ),
    Field(
        'Revenue',
        'string',
        'Whether the session ended in a completed transaction.',
        codes={'FALSE': 'no completed transaction', 'TRUE': 'completed transaction'},
    ),
)

DATASET = DatasetDefinition(
    dataset_id='online-shoppers-purchasing-intention-dataset-uci-468',
    version='1.0.0',
    title='Online Shoppers Purchasing Intention Dataset',
    description='The source records shopping sessions including page-category activity and purchase status.',
    homepage='https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Sakar et al. (2019), Real-time prediction of online shoppers’ purchasing intention. UCI dataset DOI 10.24432/C5F88Q',
    download_description='UCI accession 468 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip'),
    ),
    tables=(
        TableSpec(
            name='sessions',
            source_file='source.zip',
            description='One web shopping session in the provider sample.',
            fields=FIELDS,
            expected_rows=12330,
            archive_member='online_shoppers_intention.csv',
        ),
    ),
    notes=(
        'The publisher sampled one session per distinct user across a one-year period. User IDs are not released.',
        'Page activity accumulates as the session proceeds. The file does not include event times or pre-visit snapshots of the Google Analytics metrics.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
