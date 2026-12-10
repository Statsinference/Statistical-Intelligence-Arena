"""Build the documented source release from its public publisher file."""

import re
from io import BytesIO, StringIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    return BytesIO(data)


def _arff(source, encoding):
    text = source.getvalue().decode(encoding)
    attributes = []
    for line in text.splitlines():
        match = re.match(r"^\s*@attribute\s+([^\s]+)", line, re.I)
        if match:
            attributes.append(match[1].strip("'\""))
    data = re.split(r"(?im)^\s*@data\s*$", text, maxsplit=1)[1]
    source = StringIO(data)
    columns = attributes
    return source, columns


FIELDS = (
    Field('seismic', 'string', 'Hazard rating for the monitored shift from the seismic assessment method.', codes={'a': 'Lack of hazard', 'b': 'Low hazard', 'c': 'High hazard', 'd': 'Danger state'}),
    Field('seismoacoustic', 'string', 'Hazard rating for the monitored shift from the seismoacoustic assessment method.'),
    Field('shift', 'string', 'Work type for the monitored shift.', codes={'W': 'Coal-getting', 'N': 'Preparation'}),
    Field('genergy', 'integer', 'Energy registered in the prior shift by GMax, the most active geophone monitoring the longwall.'),
    Field('gpuls', 'integer', 'Number of pulses registered by GMax in the prior shift.'),
    Field('gdenergy', 'integer', 'Prior-shift GMax energy deviation from the mean GMax energy over the preceding eight shifts, as reported.'),
    Field('gdpuls', 'integer', 'Prior-shift GMax pulse-count deviation from the mean GMax pulse count over the preceding eight shifts, as reported.'),
    Field('ghazard', 'string', 'Hazard rating for the monitored shift from seismoacoustic assessment using GMax recordings alone.'),
    Field('nbumps', 'integer', 'Total count of seismic bumps registered in the prior shift.'),
    Field('nbumps2', 'integer', 'Number of prior-shift seismic bumps with energy in [10^2, 10^3) J.'),
    Field('nbumps3', 'integer', 'Number of prior-shift seismic bumps with energy in [10^3, 10^4) J.'),
    Field('nbumps4', 'integer', 'Number of prior-shift seismic bumps with energy in [10^4, 10^5) J.'),
    Field('nbumps5', 'integer', 'Number of prior-shift seismic bumps with energy in [10^5, 10^6) J.'),
    Field('nbumps6', 'integer', 'Number of prior-shift seismic bumps with energy in [10^6, 10^7) J.'),
    Field('nbumps7', 'integer', 'Number of prior-shift seismic bumps with energy in [10^7, 10^8) J.'),
    Field('nbumps89', 'integer', 'Number of prior-shift seismic bumps with energy in [10^8, 10^10) J.'),
    Field('energy', 'integer', 'Total energy of seismic bumps registered in the prior shift.', unit='J'),
    Field('maxenergy', 'integer', 'Largest energy of a seismic bump registered in the prior shift.', unit='J'),
    Field('class', 'integer', 'Whether at least one seismic bump with energy greater than 10^4 J was registered in the following shift.', codes={0: 'No high-energy bump recorded', 1: 'High-energy bump recorded'}),
)

DATASET = DatasetDefinition(
    dataset_id='coal-mine-seismic-bumps-uci-266',
    version='1.0.0',
    title='seismic-bumps',
    description='The dataset summarizes recorded seismic and seismoacoustic activity from two longwalls in a Polish coal mine.',
    homepage='https://archive.ics.uci.edu/dataset/266/seismic+bumps',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Sikora and Wróbel, seismic-bumps source documentation. UCI dataset DOI 10.24432/C5W902',
    download_description='UCI accession 266 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/266/seismic+bumps.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/266/seismic+bumps.zip'),
    ),
    tables=(
        TableSpec(
            name='shifts',
            source_file='source.zip',
            description='One work shift on one of two mine longwalls, represented by its seismic history.',
            fields=FIELDS,
            expected_rows=2584,
            archive_member='seismic-bumps.arff',
        ),
    ),
    notes=(
        'The input variables summarize the monitored eight-hour shift. The decision label refers to the next shift. The deviations are against eight-shift means described in the source ARFF header.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        source, columns = _arff(_member(paths[spec.source_file], spec.archive_member), spec.encoding)
        frame = pd.read_csv(
            source, sep=spec.delimiter, encoding=spec.encoding,
            header=None, names=columns, skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
