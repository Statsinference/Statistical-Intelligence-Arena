"""Build the documented source release from its public publisher file."""

from io import BytesIO, StringIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    return BytesIO(data)


def _mapping(source, column, encoding):
    text = source.getvalue().decode(encoding).splitlines()
    marker = next(i for i,line in enumerate(text) if line.startswith(column + ","))
    records = [text[marker]]
    for line in text[marker+1:]:
        if not line.strip(", \t") or not line.partition(",")[0].isdigit():
            break
        records.append(line)
    source = StringIO("\n".join(records))
    return source


MEDICATION_CODES = {'No': 'not prescribed', 'Steady': 'prescribed, dose unchanged during the encounter', 'Up': 'dose increased during the encounter', 'Down': 'dose decreased during the encounter'}


ENCOUNTERS_FIELDS = (
    Field('encounter_id', 'integer', 'Unique identifier of an encounter.'),
    Field('patient_nbr', 'integer', 'Unique identifier of a patient.'),
    Field('race', 'string', 'Values: Caucasian, Asian, African American, Hispanic, and other.', nullable=True, missing_values=('?',)),
    Field('gender', 'string', 'Values: male, female, and unknown/invalid.'),
    Field('age', 'string', 'Grouped in 10-year intervals: [0, 10), [10, 20),..., [90, 100).'),
    Field('weight', 'string', 'Weight in pounds.', nullable=True, missing_values=('?',)),
    Field('admission_type_id', 'integer', 'Admission type code. Joins encounters to admission_type_codes on this field.'),
    Field('discharge_disposition_id', 'integer', 'Discharge disposition code. Joins encounters to discharge_disposition_codes on this field.'),
    Field('admission_source_id', 'integer', 'Admission source code. Joins encounters to admission_source_codes on this field.'),
    Field('time_in_hospital', 'integer', 'Integer number of days between admission and discharge.'),
    Field('payer_code', 'string', 'Integer identifier corresponding to 23 distinct values, for example, Blue Cross/Blue Shield, Medicare, and self-pay.', nullable=True, missing_values=('?',)),
    Field('medical_specialty', 'string', 'Medical specialty.', nullable=True, missing_values=('?',)),
    Field('num_lab_procedures', 'integer', 'Number of lab tests performed during the encounter.'),
    Field('num_procedures', 'integer', 'Number of procedures (other than lab tests) performed during the encounter.'),
    Field('num_medications', 'integer', 'Number of distinct generic names administered during the encounter.'),
    Field('number_outpatient', 'integer', 'Number of outpatient visits of the patient in the year preceding the encounter.'),
    Field('number_emergency', 'integer', 'Number of emergency visits of the patient in the year preceding the encounter.'),
    Field('number_inpatient', 'integer', 'Number of inpatient visits of the patient in the year preceding the encounter.'),
    Field('diag_1', 'string', 'The primary diagnosis (coded as first three digits of ICD9); 848 distinct values.', nullable=True, missing_values=('?',)),
    Field('diag_2', 'string', 'Secondary diagnosis (coded as first three digits of ICD9); 923 distinct values.', nullable=True, missing_values=('?',)),
    Field('diag_3', 'string', 'Additional secondary diagnosis (coded as first three digits of ICD9); 954 distinct values.', nullable=True, missing_values=('?',)),
    Field('number_diagnoses', 'integer', 'Number of diagnoses entered to the system.'),
    Field('max_glu_serum', 'string', 'Maximum serum glucose result band or test not measured.', codes={'>200': 'greater than 200 mg/dL category', '>300': 'greater than 300 mg/dL category', 'Norm': 'normal', 'None': 'not measured'}),
    Field('A1Cresult', 'string', 'Hemoglobin A1c result band or test not measured.', codes={'>8': 'greater than 8%', '>7': 'between 7% and 8% as documented', 'Norm': 'normal', 'None': 'not measured'}),
    Field('metformin', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('repaglinide', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('nateglinide', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('chlorpropamide', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('glimepiride', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('acetohexamide', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('glipizide', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('glyburide', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('tolbutamide', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('pioglitazone', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('rosiglitazone', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('acarbose', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('miglitol', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('troglitazone', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('tolazamide', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('examide', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('citoglipton', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('insulin', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('glyburide-metformin', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('glipizide-metformin', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('glimepiride-pioglitazone', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('metformin-rosiglitazone', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('metformin-pioglitazone', 'string', 'Prescription and dose-change category for this diabetes medication.', codes=MEDICATION_CODES),
    Field('change', 'string', 'Whether any diabetes medication changed during the stay, including a dosage or generic-drug change.', codes={'Ch': 'change', 'No': 'no change'}),
    Field('diabetesMed', 'string', 'Whether at least one diabetes medication was prescribed for the encounter.', codes={'Yes': 'at least one prescribed', 'No': 'none prescribed'}),
    Field('readmitted', 'string', 'Time to first inpatient readmission recorded after discharge.', codes={'<30': 'less than 30 days', '>30': 'more than 30 days', 'NO': 'no readmission recorded'}),
)

ADMISSION_TYPE_CODES_FIELDS = (
    Field('admission_type_id', 'integer', 'Admission type code. Joins encounters to admission_type_codes on this field.'),
    Field('description', 'string', 'Text label for the code in this mapping block.'),
)

DISCHARGE_DISPOSITION_CODES_FIELDS = (
    Field('discharge_disposition_id', 'integer', 'Discharge disposition code. Joins encounters to discharge_disposition_codes on this field.'),
    Field('description', 'string', 'Text label for the code in this mapping block.'),
)

ADMISSION_SOURCE_CODES_FIELDS = (
    Field('admission_source_id', 'integer', 'Admission source code. Joins encounters to admission_source_codes on this field.'),
    Field('description', 'string', 'Text label for the code in this mapping block.'),
)

DATASET = DatasetDefinition(
    dataset_id='diabetes-hospital-readmissions-uci-296',
    version='1.0.0',
    title='Diabetes 130-US Hospitals for Years 1999-2008',
    description='The release extracts qualifying inpatient encounters for people with diabetes at 130 US hospitals and integrated delivery networks during 1999–2008.',
    homepage='https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Strack et al. (2014), Impact of HbA1c Measurement on Hospital Readmission Rates. UCI dataset DOI 10.24432/C5230J',
    download_description='UCI accession 296 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip'),
    ),
    tables=(
        TableSpec(
            name='encounters',
            source_file='source.zip',
            description='One qualifying inpatient encounter.',
            fields=ENCOUNTERS_FIELDS,
            expected_rows=101766,
            archive_member='diabetic_data.csv',
        ),
        TableSpec(
            name='admission_type_codes',
            source_file='source.zip',
            description='One published code and its description.',
            fields=ADMISSION_TYPE_CODES_FIELDS,
            expected_rows=8,
            archive_member='IDS_mapping.csv',
        ),
        TableSpec(
            name='discharge_disposition_codes',
            source_file='source.zip',
            description='One published code and its description.',
            fields=DISCHARGE_DISPOSITION_CODES_FIELDS,
            expected_rows=30,
            archive_member='IDS_mapping.csv',
        ),
        TableSpec(
            name='admission_source_codes',
            source_file='source.zip',
            description='One published code and its description.',
            fields=ADMISSION_SOURCE_CODES_FIELDS,
            expected_rows=25,
            archive_member='IDS_mapping.csv',
        ),
    ),
    notes=(
        'The analysis population is selected by encounter and treatment criteria described by the original study. The readmission category is defined relative to discharge.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_csv(
            _member(paths[spec.source_file], spec.archive_member), sep=spec.delimiter, encoding=spec.encoding,
            header=0, names=None, skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    for spec in (DATASET.tables[1],):
        source = _mapping(_member(paths[spec.source_file], spec.archive_member), spec.fields[0].name, spec.encoding)
        frame = pd.read_csv(
            source, sep=spec.delimiter, encoding=spec.encoding,
            header=0, names=None, skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    for spec in (DATASET.tables[2],):
        source = _mapping(_member(paths[spec.source_file], spec.archive_member), spec.fields[0].name, spec.encoding)
        frame = pd.read_csv(
            source, sep=spec.delimiter, encoding=spec.encoding,
            header=0, names=None, skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    for spec in (DATASET.tables[3],):
        source = _mapping(_member(paths[spec.source_file], spec.archive_member), spec.fields[0].name, spec.encoding)
        frame = pd.read_csv(
            source, sep=spec.delimiter, encoding=spec.encoding,
            header=0, names=None, skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
