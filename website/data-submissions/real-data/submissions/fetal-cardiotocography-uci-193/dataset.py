"""Build the documented source release from its public publisher file."""

from io import BytesIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    return BytesIO(data)


FIELDS = (
    Field('FileName', 'string', 'Source fetal trace filename.'),
    Field('Date', 'string', 'Date stored in the workbook.'),
    Field('SegFile', 'string', 'Filename identifying the annotated segment.'),
    Field('b', 'integer', 'Beginning of the annotated segment.'),
    Field('e', 'integer', 'End of the annotated segment.'),
    Field('LBE', 'integer', 'Baseline fetal heart rate estimated by the expert.'),
    Field('LB', 'integer', 'Baseline fetal heart rate estimated by the system.'),
    Field('AC', 'integer', 'Accelerations counted within the segment.'),
    Field('FM', 'integer', 'Fetal movements counted within the segment.'),
    Field('UC', 'integer', 'Uterine contractions counted within the segment.'),
    Field('ASTV', 'integer', 'Percentage of time with abnormal short-term variability.'),
    Field('MSTV', 'number', 'Mean short-term variability.'),
    Field('ALTV', 'integer', 'Percentage of time with abnormal long-term variability.'),
    Field('MLTV', 'number', 'Mean long-term variability.'),
    Field('DL', 'integer', 'Light deceleration count.'),
    Field('DS', 'integer', 'Severe deceleration count.'),
    Field('DP', 'integer', 'Prolonged deceleration count.'),
    Field('DR', 'integer', 'Repetitive deceleration count.'),
    Field('Width', 'integer', 'Fetal heart-rate histogram width.'),
    Field('Min', 'integer', 'Minimum of the fetal heart-rate histogram.'),
    Field('Max', 'integer', 'Maximum of the fetal heart-rate histogram.'),
    Field('Nmax', 'integer', 'Number of histogram peaks.'),
    Field('Nzeros', 'integer', 'Number of histogram zero bins.'),
    Field('Mode', 'integer', 'Mode of the heart-rate histogram.'),
    Field('Mean', 'integer', 'Mean of the heart-rate histogram.'),
    Field('Median', 'integer', 'Median of the heart-rate histogram.'),
    Field('Variance', 'integer', 'Variance of the heart-rate histogram.'),
    Field('Tendency', 'integer', 'Histogram trend code.'),
    Field('A', 'integer', 'Indicator for cardiotocography morphology class A.'),
    Field('B', 'integer', 'Indicator for cardiotocography morphology class B.'),
    Field('C', 'integer', 'Indicator for cardiotocography morphology class C.'),
    Field('D', 'integer', 'Indicator for cardiotocography morphology class D.'),
    Field('E', 'integer', 'Indicator for cardiotocography morphology class E.'),
    Field('AD', 'integer', 'Indicator for cardiotocography morphology class AD.'),
    Field('DE', 'integer', 'Indicator for cardiotocography morphology class DE.'),
    Field('LD', 'integer', 'Indicator for cardiotocography morphology class LD.'),
    Field('FS', 'integer', 'Indicator for cardiotocography morphology class FS.'),
    Field('SUSP', 'integer', 'Indicator for cardiotocography morphology class SUSP.'),
    Field('CLASS', 'integer', 'Expert morphology class.'),
    Field('NSP', 'integer', 'Expert fetal state (normal, suspect or pathologic).', codes={1: 'normal', 2: 'suspect', 3: 'pathologic'}),
)

DATASET = DatasetDefinition(
    dataset_id='fetal-cardiotocography-uci-193',
    version='1.0.0',
    title='Cardiotocography',
    description='The University of Porto dataset comes from fetal heart-rate and uterine contraction traces. Obstetricians provided morphology and fetal-state classifications.',
    homepage='https://archive.ics.uci.edu/dataset/193/cardiotocography',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Ayres-de-Campos et al. (2000), SisPorto 2.0. UCI dataset DOI 10.24432/C51S4N',
    download_description='UCI accession 193 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/193/cardiotocography.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/193/cardiotocography.zip'),
    ),
    tables=(
        TableSpec(
            name='segments',
            source_file='source.zip',
            description='One annotated fetal heart-rate segment.',
            fields=FIELDS,
            expected_rows=2126,
            archive_member='CTG.xls',
        ),
    ),
    notes=(
        "This package uses the workbook's Raw Data sheet, which retains trace identifiers and segment limits. The Data sheet contains alternate per-unit-time summaries of the same segments.",
        'The source Excel date cell is rendered as ISO 8601 text; one empty worksheet spacer and three summary rows are excluded.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_excel(
            _member(paths[spec.source_file], spec.archive_member), sheet_name='Raw Data',
            skiprows=[1], nrows=2126,
            engine='calamine', dtype=object, keep_default_na=False,
        )
        frame["Date"] = frame["Date"].map(lambda value: value.isoformat() if hasattr(value, "isoformat") else value)
        tables[spec.name] = frame
    return tables
