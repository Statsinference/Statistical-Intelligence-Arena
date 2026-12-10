"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

FIELDS = (
    Field('X', 'integer', 'x-axis spatial coordinate within the Montesinho park map: 1 to 9.'),
    Field('Y', 'integer', 'y-axis spatial coordinate within the Montesinho park map: 2 to 9.'),
    Field('month', 'string', "month of the year: 'jan' to 'dec'."),
    Field('day', 'string', "day of the week: 'mon' to 'sun'."),
    Field('FFMC', 'number', 'Fine Fuel Moisture Code, an index of moisture in litter and other fine fuels.'),
    Field('DMC', 'number', 'Duff Moisture Code, an index of moisture in loosely compacted organic layers.'),
    Field('DC', 'number', 'Drought Code, an index of moisture in deep, compact organic layers.'),
    Field('ISI', 'number', 'Initial Spread Index, an index of the potential initial rate of fire spread.'),
    Field('temp', 'number', 'Outside temperature recorded at fire detection.', unit='°C'),
    Field('RH', 'integer', 'Outside relative humidity recorded at fire detection.', unit='%'),
    Field('wind', 'number', 'Outside wind speed recorded at fire detection.', unit='km/h'),
    Field('rain', 'number', 'Precipitation accumulated over the preceding 30 minutes. The source denotes the unit as mm/m2.', unit='mm/m2'),
    Field('area', 'number', 'Recorded total burned area on the original scale, including published zero values.', unit='ha'),
)

DATASET = DatasetDefinition(
    dataset_id='forest-fires-uci-162',
    version='1.0.0',
    title='Forest Fires',
    description='Fire and weather records are from Montesinho Natural Park in northeastern Portugal.',
    homepage='https://archive.ics.uci.edu/dataset/162/forest+fires',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Cortez and Morais (2007), A Data Mining Approach to Predict Forest Fires using Meteorological Data. UCI dataset DOI 10.24432/C5D88D',
    download_description='UCI accession 162 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/162/forest+fires.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/162/forest+fires.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One recorded fire with weather, location grid and burned area.',
            fields=FIELDS,
            expected_rows=517,
            archive_member='forestfires.csv',
        ),
    ),
    notes=(
        'The published table stores area in hectares. Cortez and Morais applied log(1 + area) for model fitting in the paper. The table retains the source values, including zeros.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
