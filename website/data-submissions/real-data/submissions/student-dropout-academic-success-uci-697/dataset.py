"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

YES_NO = {0: "no", 1: "yes"}

MARITAL_STATUS = {
    1: 'single',
    2: 'married',
    3: 'widowed',
    4: 'divorced',
    5: 'de facto union',
    6: 'legally separated',
}

APPLICATION_MODE = {
    1: 'first phase, general contingent',
    2: 'Ordinance No. 612/93',
    5: 'first phase, Azores special contingent',
    7: 'holders of other higher-education qualifications',
    10: 'Ordinance No. 854-B/99',
    15: 'international student (bachelor)',
    16: 'first phase, Madeira special contingent',
    17: 'second phase, general contingent',
    18: 'third phase, general contingent',
    26: 'Ordinance 533-A/99, item b2 (different plan)',
    27: 'Ordinance 533-A/99, item b3 (other institution)',
    39: 'over 23 years old',
    42: 'Transfer',
    43: 'Change of course',
    44: 'technological specialization diploma',
    51: 'change of institution or course',
    53: 'short-cycle diploma',
    57: 'international change of institution or course',
}

COURSES = {
    33: 'Biofuel Production Technologies',
    171: 'Animation and Multimedia Design',
    8014: 'Social Service (evening attendance)',
    9003: 'Agronomy',
    9070: 'Communication Design',
    9085: 'Veterinary Nursing',
    9119: 'Informatics Engineering',
    9130: 'Equinculture',
    9147: 'Management',
    9238: 'Social Service',
    9254: 'Tourism',
    9500: 'Nursing',
    9556: 'Oral Hygiene',
    9670: 'Advertising and Marketing Management',
    9773: 'Journalism and Communication',
    9853: 'Basic Education',
    9991: 'Management (evening attendance)',
}

PREVIOUS_QUALIFICATIONS = {
    1: 'secondary education',
    2: 'higher education, bachelor’s degree',
    3: 'higher education, degree',
    4: 'higher education, master’s',
    5: 'higher education, doctorate',
    6: 'higher education attendance',
    9: 'incomplete 12th year',
    10: 'incomplete 11th year',
    12: 'other 11th-year schooling',
    14: '10th year of schooling',
    15: 'incomplete 10th year',
    19: 'basic education, third cycle or equivalent',
    38: 'basic education, second cycle or equivalent',
    39: 'technological specialization course',
    40: 'higher education, first-cycle degree',
    42: 'professional higher technical course',
    43: 'higher education, second-cycle master’s',
}

NATIONALITIES = {
    1: 'Portuguese',
    2: 'German',
    6: 'Spanish',
    11: 'Italian',
    13: 'Dutch',
    14: 'English',
    17: 'Lithuanian',
    21: 'Angolan',
    22: 'Cape Verdean',
    24: 'Guinean',
    25: 'Mozambican',
    26: 'Santomean',
    32: 'Turkish',
    41: 'Brazilian',
    62: 'Romanian',
    100: 'Moldova (Republic of)',
    101: 'Mexican',
    103: 'Ukrainian',
    105: 'Russian',
    108: 'Cuban',
    109: 'Colombian',
}

MOTHER_QUALIFICATIONS = {
    1: 'secondary education, 12th year or equivalent',
    2: 'higher education, bachelor’s degree',
    3: 'higher education, degree',
    4: 'higher education, master’s',
    5: 'higher education, doctorate',
    6: 'higher education attendance',
    9: 'incomplete 12th year',
    10: 'incomplete 11th year',
    11: 'old seventh year of schooling',
    12: 'other 11th-year schooling',
    14: '10th year of schooling',
    18: 'general commerce course',
    19: 'basic education, third cycle or equivalent',
    22: 'technical-vocational course',
    26: 'seventh year of schooling',
    27: 'second cycle of general high school',
    29: 'incomplete ninth year',
    30: 'eighth year of schooling',
    34: 'unknown',
    35: 'cannot read or write',
    36: 'can read without completing the fourth year',
    37: 'basic education, first cycle or equivalent',
    38: 'basic education, second cycle or equivalent',
    39: 'technological specialization course',
    40: 'higher education, first-cycle degree',
    41: 'specialized higher studies course',
    42: 'professional higher technical course',
    43: 'higher education, second-cycle master’s',
    44: 'higher education, third-cycle doctorate',
}

FATHER_QUALIFICATIONS = {
    **MOTHER_QUALIFICATIONS,
    13: 'second year of complementary high school',
    20: 'complementary high school',
    25: 'incomplete complementary high school',
    31: 'general administration and commerce',
    33: 'supplementary accounting and administration',
}

def _describe_codes(description, labels):
    lines = [description]
    lines.extend(f"{code} — {label}" for code, label in sorted(labels.items()))
    return "\n".join(lines)


FIELDS = (
    Field('Marital status', 'integer', 'Student’s marital status at enrollment.', codes=MARITAL_STATUS),
    Field(
        'Application mode',
        'integer',
        _describe_codes('Admission route or application category.', APPLICATION_MODE),
    ),
    Field(
        'Application order',
        'integer',
        'Application preference rank. UCI describes values 0 through 9, with 0 as first choice.',
    ),
    Field(
        'Course',
        'integer',
        _describe_codes('Degree program code.', COURSES),
    ),
    Field('Daytime/evening attendance\t', 'integer', 'Attendance schedule for the program.', codes={0: 'evening', 1: 'daytime'}),
    Field(
        'Previous qualification',
        'integer',
        _describe_codes('Educational qualification before enrollment.', PREVIOUS_QUALIFICATIONS),
    ),
    Field('Previous qualification (grade)', 'number', 'Grade of the previous qualification on a 0–200 scale.'),
    Field(
        'Nacionality',
        'integer',
        _describe_codes(
            'Reported nationality at enrollment. Nacionality is the original header spelling.',
            NATIONALITIES,
        ),
    ),
    Field(
        "Mother's qualification",
        'integer',
        _describe_codes('Mother’s education or qualification code.', MOTHER_QUALIFICATIONS),
    ),
    Field(
        "Father's qualification",
        'integer',
        _describe_codes('Father’s education or qualification code.', FATHER_QUALIFICATIONS),
    ),
    Field(
        "Mother's occupation",
        'integer',
        'Mother’s occupation code. UCI lists categories including 0 for student, 90 for other situation and 99 for blank.',
    ),
    Field(
        "Father's occupation",
        'integer',
        'Father’s occupation code. UCI lists categories including 0 for student, 90 for other situation and 99 for blank.',
    ),
    Field('Admission grade', 'number', 'Grade used for admission on a 0–200 scale.'),
    Field('Displaced', 'integer', 'Whether the institution records the student as displaced.', codes=YES_NO),
    Field('Educational special needs', 'integer', 'Whether the student has recorded special educational needs.', codes=YES_NO),
    Field('Debtor', 'integer', 'Whether the student is recorded as a debtor.', codes=YES_NO),
    Field('Tuition fees up to date', 'integer', 'Whether tuition fee payments are current.', codes=YES_NO),
    Field('Gender', 'integer', 'Gender as coded by the publisher.', codes={0: 'female', 1: 'male'}),
    Field('Scholarship holder', 'integer', 'Whether the student holds a scholarship.', codes=YES_NO),
    Field('Age at enrollment', 'integer', 'Student age at enrollment.', unit='years'),
    Field('International', 'integer', 'Whether the institution records the student as international.', codes=YES_NO),
    Field('Curricular units 1st sem (credited)', 'integer', 'Number of curricular units credited in the 1st semester.'),
    Field('Curricular units 1st sem (enrolled)', 'integer', 'Number of curricular units enrolled in the 1st semester.'),
    Field('Curricular units 1st sem (evaluations)', 'integer', 'Number of assessments of curricular units in the first semester.'),
    Field('Curricular units 1st sem (approved)', 'integer', 'Number of curricular units passed in the first semester.'),
    Field('Curricular units 1st sem (grade)', 'number', 'Grade average in the 1st semester (between 0 and 20).'),
    Field('Curricular units 1st sem (without evaluations)', 'integer', 'Number of curricular units with no assessment in the first semester.'),
    Field('Curricular units 2nd sem (credited)', 'integer', 'Number of curricular units credited in the 2nd semester.'),
    Field('Curricular units 2nd sem (enrolled)', 'integer', 'Number of curricular units enrolled in the 2nd semester.'),
    Field('Curricular units 2nd sem (evaluations)', 'integer', 'Number of assessments of curricular units in the second semester.'),
    Field('Curricular units 2nd sem (approved)', 'integer', 'Number of curricular units passed in the second semester.'),
    Field('Curricular units 2nd sem (grade)', 'number', 'Grade average in the 2nd semester (between 0 and 20).'),
    Field('Curricular units 2nd sem (without evaluations)', 'integer', 'Number of curricular units with no assessment in the second semester.'),
    Field('Unemployment rate', 'number', 'Macroeconomic unemployment rate.', unit='%'),
    Field('Inflation rate', 'number', 'Macroeconomic inflation rate.', unit='%'),
    Field(
        'GDP',
        'number',
        'Macroeconomic GDP-related series. The public codebook gives no unit or reference period.',
    ),
    Field(
        'Target',
        'string',
        'Student status at the end of the program’s normal duration.',
        codes={'Dropout': 'dropout', 'Enrolled': 'still enrolled', 'Graduate': 'graduated'},
    ),
)

DATASET = DatasetDefinition(
    dataset_id='student-dropout-academic-success-uci-697',
    version='1.0.0',
    title="Predict Students' Dropout and Academic Success",
    description='The data integrate records from a Portuguese higher-education institution across several undergraduate programs.',
    homepage='https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Realinho et al. (2022), Predicting Student Dropout and Academic Success. UCI dataset DOI 10.24432/C5MC89',
    download_description='UCI accession 697 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/697/predict+students+dropout+and+academic+success.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/697/predict+students+dropout+and+academic+success.zip'),
    ),
    tables=(
        TableSpec(
            name='students',
            source_file='source.zip',
            description='One student record from a Portuguese higher-education institution.',
            fields=FIELDS,
            expected_rows=4424,
            archive_member='data.csv',
            delimiter=';',
        ),
    ),
    notes=(
        'The source combines information at enrollment with first- and second-semester summaries. Target is assessed at the end of the normal program duration.',
        'The field names retain the source spelling Nacionality and the trailing tab in Daytime/evening attendance.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
