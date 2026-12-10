"""Build the documented source release from its public publisher file."""

import gzip
from io import BytesIO
from zipfile import ZipFile

import pandas as pd

from real_data.schema import DatasetDefinition, Download, Field, TableSpec

def _member(path, member):
    with ZipFile(path) as archive:
        data = archive.read(member)
    if member.endswith(".gz"):
        data = gzip.decompress(data)
    return BytesIO(data)


FIELDS = (
    Field('Elevation', 'integer', 'Elevation above sea level.', unit='m'),
    Field('Aspect', 'integer', 'Compass azimuth of the slope aspect.', unit='degrees'),
    Field('Slope', 'integer', 'Slope angle.', unit='degrees'),
    Field('Horizontal_Distance_To_Hydrology', 'integer', 'Horizontal distance to the nearest surface-water feature.', unit='m'),
    Field('Vertical_Distance_To_Hydrology', 'integer', 'Signed vertical distance to the nearest surface-water feature.', unit='m'),
    Field('Horizontal_Distance_To_Roadways', 'integer', 'Horizontal distance to the nearest roadway.', unit='m'),
    Field('Hillshade_9am', 'integer', 'Hillshade on the summer solstice at 9 a.m., on a 0–255 scale.'),
    Field('Hillshade_Noon', 'integer', 'Hillshade on the summer solstice at noon, on a 0–255 scale.'),
    Field('Hillshade_3pm', 'integer', 'Hillshade on the summer solstice at 3 p.m., on a 0–255 scale.'),
    Field('Horizontal_Distance_To_Fire_Points', 'integer', 'Horizontal distance to the nearest wildfire ignition point.', unit='m'),
    Field('Wilderness_Area1', 'integer', 'Presence of the Rawah Wilderness Area.', codes={0: 'absent', 1: 'present'}),
    Field('Wilderness_Area2', 'integer', 'Presence of the Neota Wilderness Area.', codes={0: 'absent', 1: 'present'}),
    Field('Wilderness_Area3', 'integer', 'Presence of the Comanche Peak Wilderness Area.', codes={0: 'absent', 1: 'present'}),
    Field('Wilderness_Area4', 'integer', 'Presence of the Cache la Poudre Wilderness Area.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type1', 'integer', 'Presence of USFS Ecological Landtype Unit 2702.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type2', 'integer', 'Presence of USFS Ecological Landtype Unit 2703.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type3', 'integer', 'Presence of USFS Ecological Landtype Unit 2704.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type4', 'integer', 'Presence of USFS Ecological Landtype Unit 2705.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type5', 'integer', 'Presence of USFS Ecological Landtype Unit 2706.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type6', 'integer', 'Presence of USFS Ecological Landtype Unit 2717.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type7', 'integer', 'Presence of USFS Ecological Landtype Unit 3501.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type8', 'integer', 'Presence of USFS Ecological Landtype Unit 3502.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type9', 'integer', 'Presence of USFS Ecological Landtype Unit 4201.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type10', 'integer', 'Presence of USFS Ecological Landtype Unit 4703.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type11', 'integer', 'Presence of USFS Ecological Landtype Unit 4704.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type12', 'integer', 'Presence of USFS Ecological Landtype Unit 4744.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type13', 'integer', 'Presence of USFS Ecological Landtype Unit 4758.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type14', 'integer', 'Presence of USFS Ecological Landtype Unit 5101.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type15', 'integer', 'Presence of USFS Ecological Landtype Unit 5151. Its soil description is unspecified in the survey.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type16', 'integer', 'Presence of USFS Ecological Landtype Unit 6101.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type17', 'integer', 'Presence of USFS Ecological Landtype Unit 6102.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type18', 'integer', 'Presence of USFS Ecological Landtype Unit 6731.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type19', 'integer', 'Presence of USFS Ecological Landtype Unit 7101.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type20', 'integer', 'Presence of USFS Ecological Landtype Unit 7102.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type21', 'integer', 'Presence of USFS Ecological Landtype Unit 7103.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type22', 'integer', 'Presence of USFS Ecological Landtype Unit 7201.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type23', 'integer', 'Presence of USFS Ecological Landtype Unit 7202.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type24', 'integer', 'Presence of USFS Ecological Landtype Unit 7700.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type25', 'integer', 'Presence of USFS Ecological Landtype Unit 7701.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type26', 'integer', 'Presence of USFS Ecological Landtype Unit 7702.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type27', 'integer', 'Presence of USFS Ecological Landtype Unit 7709.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type28', 'integer', 'Presence of USFS Ecological Landtype Unit 7710.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type29', 'integer', 'Presence of USFS Ecological Landtype Unit 7745.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type30', 'integer', 'Presence of USFS Ecological Landtype Unit 7746.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type31', 'integer', 'Presence of USFS Ecological Landtype Unit 7755.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type32', 'integer', 'Presence of USFS Ecological Landtype Unit 7756.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type33', 'integer', 'Presence of USFS Ecological Landtype Unit 7757.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type34', 'integer', 'Presence of USFS Ecological Landtype Unit 7790.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type35', 'integer', 'Presence of USFS Ecological Landtype Unit 8703.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type36', 'integer', 'Presence of USFS Ecological Landtype Unit 8707.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type37', 'integer', 'Presence of USFS Ecological Landtype Unit 8708.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type38', 'integer', 'Presence of USFS Ecological Landtype Unit 8771.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type39', 'integer', 'Presence of USFS Ecological Landtype Unit 8772.', codes={0: 'absent', 1: 'present'}),
    Field('Soil_Type40', 'integer', 'Presence of USFS Ecological Landtype Unit 8776.', codes={0: 'absent', 1: 'present'}),
    Field('Cover_Type', 'integer', 'Forest cover designation from US Forest Service Region 2 Resource Information System data.', codes={1: 'Spruce/fir', 2: 'Lodgepole pine', 3: 'Ponderosa pine', 4: 'Cottonwood/willow', 5: 'Aspen', 6: 'Douglas-fir', 7: 'Krummholz'}),
)

DATASET = DatasetDefinition(
    dataset_id='forest-cover-type-uci-31',
    version='1.0.0',
    title='Covertype',
    description='The source maps forest cover in four wilderness areas of the Roosevelt National Forest, Colorado, using US Forest Service and USGS information.',
    homepage='https://archive.ics.uci.edu/dataset/31/covertype',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='UCI Covertype source documentation. UCI dataset DOI 10.24432/C50K5N',
    download_description='UCI accession 31 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/31/covertype.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/31/covertype.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One 30 m by 30 m forest cell.',
            fields=FIELDS,
            expected_rows=581012,
            archive_member='covtype.data.gz',
        ),
    ),
    notes=(
        'The publisher’s covtype.info gives the wilderness and USFS Ecological Landtype Unit mappings and asks users to retain attribution to Jock A. Blackard and Colorado State University.',
    ),
)


def read_tables(paths):
    """Read each declared source table in provider file order."""
    tables = {}
    for spec in (DATASET.tables[0],):
        frame = pd.read_csv(
            _member(paths[spec.source_file], spec.archive_member), sep=spec.delimiter, encoding=spec.encoding,
            header=None, names=[field.name for field in spec.fields], skiprows=0,
            dtype=str, keep_default_na=False, index_col=False,
        )
        tables[spec.name] = frame
    return tables
