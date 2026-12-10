"""Build the documented source release from its public publisher file."""

from io import BytesIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    return BytesIO(data)


MEASURED_CODES = {'f': 'not measured', 't': 'measured'}


DISCORDANT_DATA_FIELDS = (
    Field('age', 'integer', 'Age recorded with the referral.', nullable=True, missing_values=('?',)),
    Field('sex', 'string', 'Sex as recorded in the referral.', nullable=True, missing_values=('?',), codes={'M': 'male', 'F': 'female'}),
    Field('on thyroxine', 'string', 'On thyroxine.'),
    Field('query on thyroxine', 'string', 'Query on thyroxine.'),
    Field('on antithyroid medication', 'string', 'On antithyroid medication.'),
    Field('sick', 'string', 'Sick.'),
    Field('pregnant', 'string', 'Pregnant.'),
    Field('thyroid surgery', 'string', 'Thyroid surgery.'),
    Field('I131 treatment', 'string', 'I131 treatment.'),
    Field('query hypothyroid', 'string', 'Query hypothyroid.'),
    Field('query hyperthyroid', 'string', 'Query hyperthyroid.'),
    Field('lithium', 'string', 'Lithium.'),
    Field('goitre', 'string', 'Goitre.'),
    Field('tumor', 'string', 'Tumor.'),
    Field('hypopituitary', 'string', 'Hypopituitary.'),
    Field('psych', 'string', 'Psych.'),
    Field('TSH measured', 'string', 'Whether thyroid-stimulating hormone was measured in the referral record.', codes=MEASURED_CODES),
    Field('TSH', 'number', 'Source result for thyroid-stimulating hormone, paired with TSH measured.', nullable=True, missing_values=('?',)),
    Field('T3 measured', 'string', 'Whether triiodothyronine was measured in the referral record.', codes=MEASURED_CODES),
    Field('T3', 'number', 'Source result for triiodothyronine, paired with T3 measured.', nullable=True, missing_values=('?',)),
    Field('TT4 measured', 'string', 'Whether total thyroxine was measured in the referral record.', codes=MEASURED_CODES),
    Field('TT4', 'number', 'Source result for total thyroxine, paired with TT4 measured.', nullable=True, missing_values=('?',)),
    Field('T4U measured', 'string', 'Whether thyroxine uptake was measured in the referral record.', codes=MEASURED_CODES),
    Field('T4U', 'number', 'Source result for thyroxine uptake, paired with T4U measured.', nullable=True, missing_values=('?',)),
    Field('FTI measured', 'string', 'Whether free thyroxine index was measured in the referral record.', codes=MEASURED_CODES),
    Field('FTI', 'number', 'Source result for free thyroxine index, paired with FTI measured.', nullable=True, missing_values=('?',)),
    Field('TBG measured', 'string', 'Whether thyroxine-binding globulin was measured in the referral record.', codes=MEASURED_CODES),
    Field('TBG', 'string', 'Source result for thyroxine-binding globulin, paired with TBG measured.', nullable=True, missing_values=('?',)),
    Field('referral source', 'string', 'Source referral category: WEST, STMW, SVHC, SVI, SVHD, or other.'),
    Field('class_and_case_id', 'string', 'Original combination of source class token (discordant. or negative.), vertical-bar separator, and record-number token.'),
)

DISCORDANT_TEST_FIELDS = (
    Field('age', 'integer', 'Age recorded with the referral.'),
    Field('sex', 'string', 'Sex as recorded in the referral.', nullable=True, missing_values=('?',), codes={'M': 'male', 'F': 'female'}),
    Field('on thyroxine', 'string', 'On thyroxine.'),
    Field('query on thyroxine', 'string', 'Query on thyroxine.'),
    Field('on antithyroid medication', 'string', 'On antithyroid medication.'),
    Field('sick', 'string', 'Sick.'),
    Field('pregnant', 'string', 'Pregnant.'),
    Field('thyroid surgery', 'string', 'Thyroid surgery.'),
    Field('I131 treatment', 'string', 'I131 treatment.'),
    Field('query hypothyroid', 'string', 'Query hypothyroid.'),
    Field('query hyperthyroid', 'string', 'Query hyperthyroid.'),
    Field('lithium', 'string', 'Lithium.'),
    Field('goitre', 'string', 'Goitre.'),
    Field('tumor', 'string', 'Tumor.'),
    Field('hypopituitary', 'string', 'Hypopituitary.'),
    Field('psych', 'string', 'Psych.'),
    Field('TSH measured', 'string', 'Whether thyroid-stimulating hormone was measured in the referral record.', codes=MEASURED_CODES),
    Field('TSH', 'number', 'Source result for thyroid-stimulating hormone, paired with TSH measured.', nullable=True, missing_values=('?',)),
    Field('T3 measured', 'string', 'Whether triiodothyronine was measured in the referral record.', codes=MEASURED_CODES),
    Field('T3', 'number', 'Source result for triiodothyronine, paired with T3 measured.', nullable=True, missing_values=('?',)),
    Field('TT4 measured', 'string', 'Whether total thyroxine was measured in the referral record.', codes=MEASURED_CODES),
    Field('TT4', 'number', 'Source result for total thyroxine, paired with TT4 measured.', nullable=True, missing_values=('?',)),
    Field('T4U measured', 'string', 'Whether thyroxine uptake was measured in the referral record.', codes=MEASURED_CODES),
    Field('T4U', 'number', 'Source result for thyroxine uptake, paired with T4U measured.', nullable=True, missing_values=('?',)),
    Field('FTI measured', 'string', 'Whether free thyroxine index was measured in the referral record.', codes=MEASURED_CODES),
    Field('FTI', 'number', 'Source result for free thyroxine index, paired with FTI measured.', nullable=True, missing_values=('?',)),
    Field('TBG measured', 'string', 'Whether thyroxine-binding globulin was measured in the referral record.', codes=MEASURED_CODES),
    Field('TBG', 'string', 'Source result for thyroxine-binding globulin, paired with TBG measured.', nullable=True, missing_values=('?',)),
    Field('referral source', 'string', 'Source referral category: WEST, STMW, SVHC, SVI, SVHD, or other.'),
    Field('class_and_case_id', 'string', 'Original combination of source class token (discordant. or negative.), vertical-bar separator, and record-number token.'),
)

DATASET = DatasetDefinition(
    dataset_id='garvan-thyroid-disease-uci-102',
    version='1.0.0',
    title='Thyroid Disease — Garavan Discordant Release',
    description='Garavan Institute thyroid referrals were supplied by Ross Quinlan. This package covers the provider’s discordant classification release.',
    homepage='https://archive.ics.uci.edu/dataset/102/thyroid+disease',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Thyroid Disease archive, dis.names. UCI dataset DOI 10.24432/C5D010',
    download_description='UCI accession 102 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/102/thyroid+disease.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/102/thyroid+disease.zip'),
    ),
    tables=(
        TableSpec(
            name='discordant_data',
            source_file='source.zip',
            description='One thyroid referral record in the provider’s discordant classification release.',
            fields=DISCORDANT_DATA_FIELDS,
            expected_rows=2800,
            archive_member='dis.data',
        ),
        TableSpec(
            name='discordant_test',
            source_file='source.zip',
            description='One thyroid referral record in the provider’s discordant classification release.',
            fields=DISCORDANT_TEST_FIELDS,
            expected_rows=972,
            archive_member='dis.test',
        ),
    ),
    notes=(
        'The other diagnosis variants in the UCI archive are not duplicated here. Measurement flags and question-mark markers are preserved in their documented roles.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in DATASET.tables:
        frame = pd.read_csv(
            _member(paths[spec.source_file], spec.archive_member), sep=spec.delimiter, encoding=spec.encoding,
            header=None, names=[field.name for field in spec.fields], skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
