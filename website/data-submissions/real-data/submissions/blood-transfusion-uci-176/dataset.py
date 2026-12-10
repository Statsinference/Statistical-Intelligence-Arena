"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

FIELDS = (
    Field(
        'Recency (months)',
        'integer',
        'Elapsed months from the donor’s most recent donation to the history reference point.',
        unit='months',
    ),
    Field('Frequency (times)', 'integer', 'Total number of donations recorded in the donor history.', unit='donations'),
    Field(
        'Monetary (c.c. blood)',
        'integer',
        'Cumulative blood volume in the history. It equals 250 c.c. per recorded donation in all 748 rows.',
        unit='cm³',
    ),
    Field(
        'Time (months)',
        'integer',
        'Elapsed months from the donor’s first donation to the history reference point.',
        unit='months',
    ),
    Field('whether he/she donated blood in March 2007', 'integer', 'Donation at the March 2007 follow-up.', codes={0: 'no', 1: 'yes'}),
)

DATASET = DatasetDefinition(
    dataset_id='blood-transfusion-uci-176',
    version='1.0.0',
    title='Blood Transfusion Service Center',
    description='The Blood Transfusion Service Center in Hsin-Chu City, Taiwan, released a sample of donor histories.',
    homepage='https://archive.ics.uci.edu/dataset/176/blood+transfusion+service+center',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Yeh, Yang and Ting (2009), Knowledge discovery on RFM model using Bernoulli sequence. UCI dataset DOI 10.24432/C5GS39',
    download_description='UCI accession 176 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/176/blood+transfusion+service+center.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/176/blood+transfusion+service+center.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One blood donor, with donation history and March 2007 donation status.',
            fields=FIELDS,
            expected_rows=748,
            archive_member='transfusion.data',
        ),
    ),
    notes=(
        'The source codebook identifies Prof. I-Cheng Yeh as the original owner and donor.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
