"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

YES_NO = {0: "no", 1: "yes"}
MONTHLY_FREQUENCY = {
    'never': 'never',
    'less1': 'less than once a month',
    '1~3': 'one to three times a month',
    '4~8': 'four to eight times a month',
    'gt8': 'more than eight times a month',
}

FIELDS = (
    Field(
        'destination',
        'string',
        'Stated driver destination in the scenario (home, work or no urgent destination).',
    ),
    Field('passanger', 'string', 'Companion in the scenario (alone, friend(s), kid(s) or partner).'),
    Field('weather', 'string', 'Weather in the scenario (sunny, rainy or snowy).'),
    Field('temperature', 'integer', 'Scenario temperature (30, 55 or 80).', unit='°F'),
    Field('time', 'string', 'Scenario time of day (7AM, 10AM, 2PM, 6PM or 10PM).'),
    Field(
        'coupon',
        'string',
        'Coupon venue category. Restaurant ranges refer to average spending per person.',
    ),
    Field(
        'expiration',
        'string',
        'Time remaining until the coupon expires.',
        codes={'1d': 'one day', '2h': 'two hours'},
    ),
    Field('gender', 'string', 'Respondent gender category.'),
    Field(
        'age',
        'string',
        'Respondent age category. Numeric-looking labels are the published category codes.',
    ),
    Field('maritalStatus', 'string', 'Respondent marital or partner status category.'),
    Field('has_children', 'integer', 'Whether the respondent has children.', codes=YES_NO),
    Field('education', 'string', 'Respondent educational attainment category.'),
    Field('occupation', 'string', 'Respondent occupation or labor-force status category.'),
    Field('income', 'string', 'Respondent annual income bracket as recorded in dollars.'),
    Field(
        'car',
        'string',
        'Vehicle information as reported by the respondent. Empty values indicate missing entries.',
        nullable=True,
        missing_values=('',),
    ),
    Field(
        'Bar',
        'string',
        'Monthly frequency of visits to bars.',
        nullable=True,
        missing_values=('',),
        codes=MONTHLY_FREQUENCY,
    ),
    Field(
        'CoffeeHouse',
        'string',
        'Monthly frequency of visits to coffee houses.',
        nullable=True,
        missing_values=('',),
        codes=MONTHLY_FREQUENCY,
    ),
    Field(
        'CarryAway',
        'string',
        'Monthly frequency of buying takeaway food.',
        nullable=True,
        missing_values=('',),
        codes=MONTHLY_FREQUENCY,
    ),
    Field(
        'RestaurantLessThan20',
        'string',
        'Monthly frequency of visits to restaurants under $20 per person.',
        nullable=True,
        missing_values=('',),
        codes=MONTHLY_FREQUENCY,
    ),
    Field(
        'Restaurant20To50',
        'string',
        'Monthly frequency of visits to restaurants costing $20 to $50 per person.',
        nullable=True,
        missing_values=('',),
        codes=MONTHLY_FREQUENCY,
    ),
    Field(
        'toCoupon_GEQ5min',
        'integer',
        'Five-minute threshold flag for driving time to the coupon venue. It is 1 in every released row.',
        codes=YES_NO,
    ),
    Field('toCoupon_GEQ15min', 'integer', 'Fifteen-minute threshold flag for driving time to the coupon venue.', codes=YES_NO),
    Field('toCoupon_GEQ25min', 'integer', 'Twenty-five-minute threshold flag for driving time to the coupon venue.', codes=YES_NO),
    Field('direction_same', 'integer', 'Whether the venue is in the same direction as the driver’s destination.', codes=YES_NO),
    Field(
        'direction_opp',
        'integer',
        'Whether the venue is in the opposite direction. This complements direction_same in the CSV.',
        codes=YES_NO,
    ),
    Field(
        'Y',
        'integer',
        'Stated decision to go to the venue and use the coupon in the scenario.',
        codes={0: 'would decline', 1: 'would go immediately or before expiration'},
    ),
)

DATASET = DatasetDefinition(
    dataset_id='in-vehicle-coupon-survey-uci-603',
    version='1.0.0',
    title='In-Vehicle Coupon Recommendation',
    description='Participants answered Amazon Mechanical Turk questionnaires about whether they would accept an offered coupon in a stated driving scenario.',
    homepage='https://archive.ics.uci.edu/dataset/603/in+vehicle+coupon+recommendation',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Wang et al. (2017), A Bayesian Framework for Learning Rule Sets for Interpretable Classification. UCI dataset DOI 10.24432/C5GS4P',
    download_description='UCI accession 603 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/603/in+vehicle+coupon+recommendation.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/603/in+vehicle+coupon+recommendation.zip'),
    ),
    tables=(
        TableSpec(
            name='responses',
            source_file='source.zip',
            description='One survey response to a hypothetical driving and coupon scenario.',
            fields=FIELDS,
            expected_rows=12684,
            archive_member='in-vehicle-coupon-recommendation.csv',
        ),
    ),
    notes=(
        'Several scenarios were presented to each survey respondent. The CSV has no respondent identifier.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
