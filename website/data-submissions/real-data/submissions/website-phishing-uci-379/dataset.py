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
    Field('SFH', 'integer', 'Server form handler classification, describing the destination of form submissions.', codes={-1: 'Phishing-like feature', 0: 'Suspicious feature', 1: 'Legitimate-like feature'}),
    Field('popUpWidnow', 'integer', 'Pop-up-window behaviour classification. The field name uses the source spelling.', codes={-1: 'Phishing-like feature', 0: 'Suspicious feature', 1: 'Legitimate-like feature'}),
    Field('SSLfinal_State', 'integer', 'Classification of the site’s SSL/HTTPS status.', codes={-1: 'Phishing-like feature', 0: 'Suspicious feature', 1: 'Legitimate-like feature'}),
    Field('Request_URL', 'integer', 'Classification of the sources of embedded page resources.', codes={-1: 'Phishing-like feature', 0: 'Suspicious feature', 1: 'Legitimate-like feature'}),
    Field('URL_of_Anchor', 'integer', 'Classification of destinations of links embedded in the page.', codes={-1: 'Phishing-like feature', 0: 'Suspicious feature', 1: 'Legitimate-like feature'}),
    Field('web_traffic', 'integer', 'Web traffic classification.', codes={-1: 'Phishing-like feature', 0: 'Suspicious feature', 1: 'Legitimate-like feature'}),
    Field('URL_Length', 'integer', 'URL length classification.', codes={-1: 'Phishing-like feature', 0: 'Suspicious feature', 1: 'Legitimate-like feature'}),
    Field('age_of_domain', 'integer', 'Domain age classification, with the two codes declared in the ARFF.', codes={-1: 'Phishing-like feature', 1: 'Legitimate-like feature'}),
    Field('having_IP_Address', 'integer', 'Binary feature for use of a numeric IP in the URL hostname. The ARFF declares 0 and 1 without a separate polarity definition.'),
    Field('Result', 'integer', 'Final website classification in the UCI release.', codes={-1: 'Phishing', 0: 'Suspicious', 1: 'Legitimate'}),
)

DATASET = DatasetDefinition(
    dataset_id='website-phishing-uci-379',
    version='1.0.0',
    title='Website Phishing',
    description='Abdelhamid and colleagues released records of observed websites with encoded phishing indicators.',
    homepage='https://archive.ics.uci.edu/dataset/379/website+phishing',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Abdelhamid, Ayesh and Thabtah (2014), Phishing detection based Associative Classification data mining. UCI dataset DOI 10.24432/C5B301',
    download_description='UCI accession 379 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/379/website+phishing.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/379/website+phishing.zip'),
    ),
    tables=(
        TableSpec(
            name='websites',
            source_file='source.zip',
            description='One website represented by the publisher’s encoded indicators.',
            fields=FIELDS,
            expected_rows=1353,
            archive_member='PhishingData.arff',
        ),
    ),
    notes=(
        'The released Result counts are 702 phishing, 103 suspicious, and 548 legitimate. The UCI description gives the categorical direction for features on the -1/0/1 scale. The separate binary IP field is kept in its raw published encoding.',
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
