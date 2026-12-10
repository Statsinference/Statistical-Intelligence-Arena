"""Build the documented source release from its public publisher file."""

from io import BytesIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    return BytesIO(data)


CLEVELAND_FIELDS = (
    Field('age', 'integer', 'Patient age.', unit='years'),
    Field('sex', 'integer', 'Sex code in the source clinical record.', codes={0: 'female', 1: 'male'}),
    Field('cp', 'integer', 'Chest-pain type.', codes={1: 'typical angina', 2: 'atypical angina', 3: 'non-anginal pain', 4: 'asymptomatic'}),
    Field('trestbps', 'integer', 'Resting blood pressure at admission.', unit='mmHg'),
    Field('chol', 'integer', 'Serum cholesterol. The Switzerland and VA files contain source zeros with unconfirmed measurement status.', unit='mg/dL'),
    Field('fbs', 'integer', 'Whether fasting blood sugar exceeded 120 mg/dL.', codes={0: 'false', 1: 'true'}),
    Field('restecg', 'integer', 'Resting electrocardiogram category.', codes={0: 'normal', 1: 'ST-T wave abnormality', 2: 'probable or definite left ventricular hypertrophy'}),
    Field('thalach', 'integer', 'Maximum heart rate during testing.', unit='beats/min'),
    Field('exang', 'integer', 'Exercise-induced angina.', codes={0: 'no', 1: 'yes'}),
    Field('oldpeak', 'number', 'Exercise-related ST depression relative to rest.'),
    Field('slope', 'integer', 'Slope of the peak exercise ST segment.', codes={1: 'upsloping', 2: 'flat', 3: 'downsloping'}),
    Field('ca', 'integer', 'Number of major vessels seen by fluoroscopy.', nullable=True, missing_values=('?',)),
    Field('thal', 'integer', 'Thallium stress-test defect category.', nullable=True, missing_values=('?',), codes={3: 'normal', 6: 'fixed defect', 7: 'reversible defect'}),
    Field('num', 'integer', 'Angiographic heart-disease status. UCI distinguishes 0 (absence) from 1–4 (presence), and does not give separate definitions for each positive grade.'),
)

HUNGARY_FIELDS = (
    Field('age', 'integer', 'Patient age.', unit='years'),
    Field('sex', 'integer', 'Sex code in the source clinical record.', codes={0: 'female', 1: 'male'}),
    Field('cp', 'integer', 'Chest-pain type.', codes={1: 'typical angina', 2: 'atypical angina', 3: 'non-anginal pain', 4: 'asymptomatic'}),
    Field('trestbps', 'integer', 'Resting blood pressure at admission.', unit='mmHg', nullable=True, missing_values=('?',)),
    Field('chol', 'integer', 'Serum cholesterol. The Switzerland and VA files contain source zeros with unconfirmed measurement status.', unit='mg/dL', nullable=True, missing_values=('?',)),
    Field('fbs', 'integer', 'Whether fasting blood sugar exceeded 120 mg/dL.', nullable=True, missing_values=('?',), codes={0: 'false', 1: 'true'}),
    Field('restecg', 'integer', 'Resting electrocardiogram category.', nullable=True, missing_values=('?',), codes={0: 'normal', 1: 'ST-T wave abnormality', 2: 'probable or definite left ventricular hypertrophy'}),
    Field('thalach', 'integer', 'Maximum heart rate during testing.', unit='beats/min', nullable=True, missing_values=('?',)),
    Field('exang', 'integer', 'Exercise-induced angina.', nullable=True, missing_values=('?',), codes={0: 'no', 1: 'yes'}),
    Field('oldpeak', 'number', 'Exercise-related ST depression relative to rest.'),
    Field('slope', 'integer', 'Slope of the peak exercise ST segment.', nullable=True, missing_values=('?',), codes={1: 'upsloping', 2: 'flat', 3: 'downsloping'}),
    Field('ca', 'integer', 'Number of major vessels seen by fluoroscopy.', nullable=True, missing_values=('?',)),
    Field('thal', 'integer', 'Thallium stress-test defect category.', nullable=True, missing_values=('?',), codes={3: 'normal', 6: 'fixed defect', 7: 'reversible defect'}),
    Field('num', 'integer', 'Angiographic heart-disease status. UCI distinguishes 0 (absence) from 1–4 (presence), and does not give separate definitions for each positive grade.'),
)

SWITZERLAND_FIELDS = (
    Field('age', 'integer', 'Patient age.', unit='years'),
    Field('sex', 'integer', 'Sex code in the source clinical record.', codes={0: 'female', 1: 'male'}),
    Field('cp', 'integer', 'Chest-pain type.', codes={1: 'typical angina', 2: 'atypical angina', 3: 'non-anginal pain', 4: 'asymptomatic'}),
    Field('trestbps', 'integer', 'Resting blood pressure at admission.', unit='mmHg', nullable=True, missing_values=('?',)),
    Field('chol', 'integer', 'Serum cholesterol. The Switzerland and VA files contain source zeros with unconfirmed measurement status.', unit='mg/dL'),
    Field('fbs', 'integer', 'Whether fasting blood sugar exceeded 120 mg/dL.', nullable=True, missing_values=('?',), codes={0: 'false', 1: 'true'}),
    Field('restecg', 'integer', 'Resting electrocardiogram category.', nullable=True, missing_values=('?',), codes={0: 'normal', 1: 'ST-T wave abnormality', 2: 'probable or definite left ventricular hypertrophy'}),
    Field('thalach', 'integer', 'Maximum heart rate during testing.', unit='beats/min', nullable=True, missing_values=('?',)),
    Field('exang', 'integer', 'Exercise-induced angina.', nullable=True, missing_values=('?',), codes={0: 'no', 1: 'yes'}),
    Field('oldpeak', 'number', 'Exercise-related ST depression relative to rest.', nullable=True, missing_values=('?',)),
    Field('slope', 'integer', 'Slope of the peak exercise ST segment.', nullable=True, missing_values=('?',), codes={1: 'upsloping', 2: 'flat', 3: 'downsloping'}),
    Field('ca', 'integer', 'Number of major vessels seen by fluoroscopy.', nullable=True, missing_values=('?',)),
    Field('thal', 'integer', 'Thallium stress-test defect category.', nullable=True, missing_values=('?',), codes={3: 'normal', 6: 'fixed defect', 7: 'reversible defect'}),
    Field('num', 'integer', 'Angiographic heart-disease status. UCI distinguishes 0 (absence) from 1–4 (presence), and does not give separate definitions for each positive grade.'),
)

VA_LONG_BEACH_FIELDS = (
    Field('age', 'integer', 'Patient age.', unit='years'),
    Field('sex', 'integer', 'Sex code in the source clinical record.', codes={0: 'female', 1: 'male'}),
    Field('cp', 'integer', 'Chest-pain type.', codes={1: 'typical angina', 2: 'atypical angina', 3: 'non-anginal pain', 4: 'asymptomatic'}),
    Field('trestbps', 'integer', 'Resting blood pressure at admission.', unit='mmHg', nullable=True, missing_values=('?',)),
    Field('chol', 'integer', 'Serum cholesterol. The Switzerland and VA files contain source zeros with unconfirmed measurement status.', unit='mg/dL', nullable=True, missing_values=('?',)),
    Field('fbs', 'integer', 'Whether fasting blood sugar exceeded 120 mg/dL.', nullable=True, missing_values=('?',), codes={0: 'false', 1: 'true'}),
    Field('restecg', 'integer', 'Resting electrocardiogram category.', codes={0: 'normal', 1: 'ST-T wave abnormality', 2: 'probable or definite left ventricular hypertrophy'}),
    Field('thalach', 'integer', 'Maximum heart rate during testing.', unit='beats/min', nullable=True, missing_values=('?',)),
    Field('exang', 'integer', 'Exercise-induced angina.', nullable=True, missing_values=('?',), codes={0: 'no', 1: 'yes'}),
    Field('oldpeak', 'number', 'Exercise-related ST depression relative to rest.', nullable=True, missing_values=('?',)),
    Field('slope', 'integer', 'Slope of the peak exercise ST segment.', nullable=True, missing_values=('?',), codes={1: 'upsloping', 2: 'flat', 3: 'downsloping'}),
    Field('ca', 'integer', 'Number of major vessels seen by fluoroscopy.', nullable=True, missing_values=('?',)),
    Field('thal', 'integer', 'Thallium stress-test defect category.', nullable=True, missing_values=('?',), codes={3: 'normal', 6: 'fixed defect', 7: 'reversible defect'}),
    Field('num', 'integer', 'Angiographic heart-disease status. UCI distinguishes 0 (absence) from 1–4 (presence), and does not give separate definitions for each positive grade.'),
)

DATASET = DatasetDefinition(
    dataset_id='heart-disease-uci-45',
    version='1.0.0',
    title='Heart Disease',
    description='The repository brings together the Cleveland, Hungary, Switzerland and Long Beach VA heart disease databases.',
    homepage='https://archive.ics.uci.edu/dataset/45/heart+disease',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Janosi, Steinbrunn, Pfisterer and Detrano, Heart Disease. UCI dataset DOI 10.24432/C52P4X',
    download_description='UCI accession 45 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/45/heart+disease.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/45/heart+disease.zip'),
    ),
    tables=(
        TableSpec(
            name='cleveland',
            source_file='source.zip',
            description='One patient in the provider’s processed 14-field cohort.',
            fields=CLEVELAND_FIELDS,
            expected_rows=303,
            archive_member='processed.cleveland.data',
        ),
        TableSpec(
            name='hungary',
            source_file='source.zip',
            description='One patient in the provider’s processed 14-field cohort.',
            fields=HUNGARY_FIELDS,
            expected_rows=294,
            archive_member='processed.hungarian.data',
        ),
        TableSpec(
            name='switzerland',
            source_file='source.zip',
            description='One patient in the provider’s processed 14-field cohort.',
            fields=SWITZERLAND_FIELDS,
            expected_rows=123,
            archive_member='processed.switzerland.data',
        ),
        TableSpec(
            name='va_long_beach',
            source_file='source.zip',
            description='One patient in the provider’s processed 14-field cohort.',
            fields=VA_LONG_BEACH_FIELDS,
            expected_rows=200,
            archive_member='processed.va.data',
        ),
    ),
    notes=(
        'The documented 14-variable versions are included. They are processed releases of the larger 76-attribute source records. Other raw formats and duplicate exports in the same ZIP are outside this package’s scope.',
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
