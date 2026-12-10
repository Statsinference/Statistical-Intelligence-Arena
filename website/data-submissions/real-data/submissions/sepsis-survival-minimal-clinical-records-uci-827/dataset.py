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


PRIMARY_COHORT_FIELDS = (
    Field('age_years', 'integer', 'Age at the indexed admission.', unit='years'),
    Field('sex_0male_1female', 'integer', 'Recorded sex.', codes={0: 'male', 1: 'female'}),
    Field('episode_number', 'integer', 'One-based septic episode number in the published admission data. The UCI dictionary calls it a count of prior episodes, while the paper counts episodes experienced by the patient.'),
    Field('hospital_outcome_1alive_0dead', 'integer', 'Recorded survival status for the hospitalization.', codes={0: 'died', 1: 'alive'}),
)

DATASET = DatasetDefinition(
    dataset_id='sepsis-survival-minimal-clinical-records-uci-827',
    version='1.0.0',
    title='Sepsis Survival Minimal Clinical Records',
    description='The published files contain hospital admission records from Norway in 2011–2012 and a small South Korean external cohort.',
    homepage='https://archive.ics.uci.edu/dataset/827/sepsis+survival+minimal+clinical+records',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Chicco and Jurman (2020), Survival prediction of patients with sepsis. UCI dataset DOI 10.24432/C53C8N',
    download_description='UCI accession 827 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/827/sepsis+survival+minimal+clinical+records.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/827/sepsis+survival+minimal+clinical+records.zip'),
    ),
    tables=(
        TableSpec(
            name='primary_cohort',
            source_file='source.zip',
            description='One hospital admission in the named sepsis cohort.',
            fields=PRIMARY_COHORT_FIELDS,
            expected_rows=110204,
            archive_member='s41598-020-73558-3_sepsis_survival_dataset.zip::s41598-020-73558-3_sepsis_survival_primary_cohort.csv',
        ),
        TableSpec(
            name='study_cohort',
            source_file='source.zip',
            description='One hospital admission in the named sepsis cohort.',
            fields=PRIMARY_COHORT_FIELDS,
            expected_rows=19051,
            archive_member='s41598-020-73558-3_sepsis_survival_dataset.zip::s41598-020-73558-3_sepsis_survival_study_cohort.csv',
        ),
        TableSpec(
            name='validation_cohort',
            source_file='source.zip',
            description='One hospital admission in the named sepsis cohort.',
            fields=PRIMARY_COHORT_FIELDS,
            expected_rows=137,
            archive_member='s41598-020-73558-3_sepsis_survival_dataset.zip::s41598-020-73558-3_sepsis_survival_validation_cohort.csv',
        ),
    ),
    notes=(
        'The episode column is preserved as one-based. The study reports mean length of stay, and the release supplies only the binary hospital outcome.',
        'The outcome is the recorded hospital status. The paper’s 9.351-day figure refers to typical stay duration, and the table has no record-level follow-up time.',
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
