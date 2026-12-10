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


PARENT_EDUCATION = {
    0: 'no formal education',
    1: 'primary education (fourth grade)',
    2: 'fifth through ninth grade',
    3: 'secondary education',
    4: 'higher education',
}

MATHEMATICS_FIELDS = (
    Field('school', 'string', "student's school (binary: 'GP' - Gabriel Pereira or 'MS' - Mousinho da Silveira)."),
    Field('sex', 'string', "student's sex (binary: 'F' - female or 'M' - male)."),
    Field('age', 'integer', "student's age (numeric: from 15 to 22)."),
    Field('address', 'string', "student's home address type (binary: 'U' - urban or 'R' - rural)."),
    Field('famsize', 'string', "family size (binary: 'LE3' - less or equal to 3 or 'GT3' - greater than 3)."),
    Field('Pstatus', 'string', "parent's cohabitation status (binary: 'T' - living together or 'A' - apart)."),
    Field('Medu', 'integer', 'Mother’s education level.', codes=PARENT_EDUCATION),
    Field('Fedu', 'integer', 'Father’s education level.', codes=PARENT_EDUCATION),
    Field('Mjob', 'string', "mother's job (nominal: 'teacher', 'health' care related, civil 'services' (e.g. administrative or police), 'at_home' or 'other')."),
    Field('Fjob', 'string', "father's job (nominal: 'teacher', 'health' care related, civil 'services' (e.g. administrative or police), 'at_home' or 'other')."),
    Field('reason', 'string', "reason to choose this school (nominal: close to 'home', school 'reputation', 'course' preference or 'other')."),
    Field('guardian', 'string', "student's guardian (nominal: 'mother', 'father' or 'other')."),
    Field('traveltime', 'integer', 'home to school travel time (numeric: 1 - <15 min., 2 - 15 to 30 min., 3 - 30 min. to 1 hour, or 4 - >1 hour).'),
    Field('studytime', 'integer', 'weekly study time (numeric: 1 - <2 hours, 2 - 2 to 5 hours, 3 - 5 to 10 hours, or 4 - >10 hours).'),
    Field(
        'failures',
        'integer',
        'Recorded number of prior class failures. The tables contain codes 0 through 3, while the source dictionary’s stated coding differs.',
    ),
    Field('schoolsup', 'string', 'extra educational support (binary: yes or no).'),
    Field('famsup', 'string', 'family educational support (binary: yes or no).'),
    Field('paid', 'string', 'extra paid classes within the course subject (Math or Portuguese) (binary: yes or no).'),
    Field('activities', 'string', 'extra-curricular activities (binary: yes or no).'),
    Field('nursery', 'string', 'attended nursery school (binary: yes or no).'),
    Field('higher', 'string', 'wants to take higher education (binary: yes or no).'),
    Field('internet', 'string', 'Internet access at home (binary: yes or no).'),
    Field('romantic', 'string', 'with a romantic relationship (binary: yes or no).'),
    Field('famrel', 'integer', 'quality of family relationships (numeric: from 1 - very bad to 5 - excellent).'),
    Field('freetime', 'integer', 'free time after school (numeric: from 1 - very low to 5 - very high).'),
    Field('goout', 'integer', 'going out with friends (numeric: from 1 - very low to 5 - very high).'),
    Field('Dalc', 'integer', 'workday alcohol consumption (numeric: from 1 - very low to 5 - very high).'),
    Field('Walc', 'integer', 'weekend alcohol consumption (numeric: from 1 - very low to 5 - very high).'),
    Field('health', 'integer', 'current health status (numeric: from 1 - very bad to 5 - very good).'),
    Field('absences', 'integer', 'number of school absences (numeric: from 0 to 93).'),
    Field(
        'G1',
        'integer',
        'Grade for this subject in the first period of the school year, on a 0–20 scale.',
    ),
    Field(
        'G2',
        'integer',
        'Grade for this subject in the second period of the school year, on a 0–20 scale.',
    ),
    Field('G3', 'integer', 'Final grade for this subject, issued in the third period on a 0–20 scale.'),
)

DATASET = DatasetDefinition(
    dataset_id='student-performance-uci-320',
    version='1.0.0',
    title='Student Performance',
    description='The data combine reports and questionnaires from two Portuguese secondary schools in Mathematics and Portuguese.',
    homepage='https://archive.ics.uci.edu/dataset/320/student+performance',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Cortez and Silva (2008), Using Data Mining to Predict Secondary School Student Performance. UCI dataset DOI 10.24432/C5TG7T',
    download_description='UCI accession 320 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/320/student+performance.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/320/student+performance.zip'),
    ),
    tables=(
        TableSpec(
            name='mathematics',
            source_file='source.zip',
            description='One student’s record for this school subject.',
            fields=MATHEMATICS_FIELDS,
            expected_rows=395,
            archive_member='student.zip::student-mat.csv',
            delimiter=';',
        ),
        TableSpec(
            name='portuguese',
            source_file='source.zip',
            description='One student’s record for this school subject.',
            fields=MATHEMATICS_FIELDS,
            expected_rows=649,
            archive_member='student.zip::student-por.csv',
            delimiter=';',
        ),
    ),
    notes=(
        'The source ships a 13-field matching script in student-merge.R. It produces 382 joined rows. The file has no student ID and the matching fields repeat in each table.',
        'G1, G2 and G3 represent successive grade measurement points for the same subject.',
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
