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
    Field('erythema', 'integer', 'Erythema on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('scaling', 'integer', 'Scaling on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('definite-borders', 'integer', 'Definite-borders on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('itching', 'integer', 'Itching on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('koebner phenomenon', 'integer', 'Koebner phenomenon on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('polygonal papules', 'integer', 'Polygonal papules on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('follicular papules', 'integer', 'Follicular papules on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('oral-mucosal involvement', 'integer', 'Oral-mucosal involvement on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('knee elbow involvement', 'integer', 'Knee elbow involvement on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('scalp involvement', 'integer', 'Scalp involvement on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('family history', 'integer', 'Family history of at least one of the six included diseases.', codes={0: 'no recorded family history', 1: 'family history present'}),
    Field('melanin incontinence', 'integer', 'Melanin incontinence on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('eosinophils in the infiltrate', 'integer', 'Eosinophils in the infiltrate on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('pnl infiltrate', 'integer', 'Polymorphonuclear leukocyte infiltration on microscopy, scored on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('fibrosis of the papillary dermis', 'integer', 'Fibrosis of the papillary dermis on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('exocytosis', 'integer', 'Exocytosis on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('acanthosis', 'integer', 'Acanthosis on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('hyperkeratosis', 'integer', 'Hyperkeratosis on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('parakeratosis', 'integer', 'Parakeratosis on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('clubbing of the rete ridges', 'integer', 'Clubbing of the rete ridges on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('elongation of the rete ridges', 'integer', 'Elongation of the rete ridges on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('thinning of the suprapapillary epidermis', 'integer', 'Thinning of the suprapapillary epidermis on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('spongiform pustule', 'integer', 'Spongiform pustule on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('munro microabcess', 'integer', 'Munro microabcess on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('focal hypergranulosis', 'integer', 'Focal hypergranulosis on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('disappearance of the granular layer', 'integer', 'Disappearance of the granular layer on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('vacuolisation and damage of the basal layer', 'integer', 'Vacuolisation and damage of the basal layer on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('spongiosis', 'integer', 'Spongiosis on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('saw-tooth appearance of retes', 'integer', 'Saw-tooth appearance of retes on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('follicular horn plug', 'integer', 'Follicular horn plug on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('perifollicular parakeratosis', 'integer', 'Perifollicular parakeratosis on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('inflammatory monoluclear infiltrate', 'integer', 'Inflammatory monoluclear infiltrate on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('band-like infiltrate', 'integer', 'Band-like infiltrate on the source 0–3 scale.', codes={0: 'absent', 1: 'lower intermediate degree', 2: 'higher intermediate degree', 3: 'greatest degree'}),
    Field('age', 'integer', 'Patient age.', nullable=True, missing_values=('?',)),
    Field('class', 'integer', 'Erythemato-squamous disease diagnosis code.', codes={1: 'psoriasis', 2: 'seborrheic dermatitis', 3: 'lichen planus', 4: 'pityriasis rosea', 5: 'chronic dermatitis', 6: 'pityriasis rubra pilaris'}),
)

DATASET = DatasetDefinition(
    dataset_id='dermatology-uci-33',
    version='1.0.0',
    title='Dermatology',
    description='The clinicians assembled dermatology cases for distinguishing six erythemato-squamous diseases.',
    homepage='https://archive.ics.uci.edu/dataset/33/dermatology',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Güvenir, Demiröz and Ilter (1998), Learning differential diagnosis of erythemato-squamous diseases. UCI dataset DOI 10.24432/C5FK5P',
    download_description='UCI accession 33 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/33/dermatology.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/33/dermatology.zip'),
    ),
    tables=(
        TableSpec(
            name='records',
            source_file='source.zip',
            description='One patient with an erythemato-squamous diagnosis.',
            fields=FIELDS,
            expected_rows=366,
            archive_member='dermatology.data',
        ),
    ),
    notes=(
        'Age and family history have different meanings from severity scores. The release does not supply patient identifiers or dates.',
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
