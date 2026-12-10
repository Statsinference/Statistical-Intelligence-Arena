"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

FIELDS = (
    Field('name', 'string', 'Original recording name containing subject-like and recording tokens. The number of distinct recording prefixes differs from the reported number of subjects.'),
    Field('MDVP:Fo(Hz)', 'number', 'Mean vocal fundamental frequency.', unit='Hz'),
    Field('MDVP:Fhi(Hz)', 'number', 'Maximum vocal fundamental frequency.', unit='Hz'),
    Field('MDVP:Flo(Hz)', 'number', 'Minimum vocal fundamental frequency.', unit='Hz'),
    Field('MDVP:Jitter(%)', 'number', 'MDVP relative variation in fundamental period. Values are kept on the published scale.', unit='Abs'),
    Field('MDVP:Jitter(Abs)', 'number', 'MDVP absolute variation in fundamental period. The archived dictionary does not state the unit for these values.'),
    Field('MDVP:RAP', 'number', 'Relative average perturbation of the fundamental period.'),
    Field('MDVP:PPQ', 'number', 'Period perturbation quotient.'),
    Field('Jitter:DDP', 'number', 'Jitter measure based on differences between consecutive periods.'),
    Field('MDVP:Shimmer', 'number', 'MDVP relative amplitude perturbation.', unit='dB'),
    Field('MDVP:Shimmer(dB)', 'number', 'MDVP amplitude perturbation on the decibel scale.', unit='dB'),
    Field('Shimmer:APQ3', 'number', 'Three-period amplitude perturbation quotient.'),
    Field('Shimmer:APQ5', 'number', 'Five-period amplitude perturbation quotient.'),
    Field('MDVP:APQ', 'number', 'MDVP amplitude perturbation quotient.'),
    Field('Shimmer:DDA', 'number', 'Shimmer measure based on differences between consecutive amplitudes.'),
    Field('NHR', 'number', 'Ratio of noise to harmonic components.'),
    Field('HNR', 'number', 'Ratio of harmonic to noise components.'),
    Field('status', 'integer', 'Diagnosis group of the recorded subject.', codes={0: 'healthy control', 1: "Parkinson's disease"}),
    Field('RPDE', 'number', 'Recurrence period density entropy, a nonlinear measure.'),
    Field('DFA', 'number', 'Detrended fluctuation analysis exponent.'),
    Field('spread1', 'number', 'First published nonlinear measure of fundamental frequency variation.'),
    Field('spread2', 'number', 'Second published nonlinear measure of fundamental frequency variation.'),
    Field('D2', 'number', 'Correlation dimension, a nonlinear measure.'),
    Field('PPE', 'number', 'Pitch period entropy, a measure of fundamental frequency variation.'),
)

DATASET = DatasetDefinition(
    dataset_id='parkinsons-uci-174',
    version='1.0.0',
    title='Parkinsons',
    description='The Oxford voice-measurement study collected sustained phonations from participants with Parkinson’s disease and healthy controls.',
    homepage='https://archive.ics.uci.edu/dataset/174/parkinsons',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Little et al. (2009), Suitability of dysphonia measurements for telemonitoring of Parkinson’s disease. UCI dataset DOI 10.24432/C59C74',
    download_description='UCI accession 174 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/174/parkinsons.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/174/parkinsons.zip'),
    ),
    tables=(
        TableSpec(
            name='voice_recordings',
            source_file='source.zip',
            description='One sustained-vowel recording from a study participant.',
            fields=FIELDS,
            expected_rows=195,
            archive_member='parkinsons.data',
        ),
    ),
    notes=(
        'The source reports 31 subjects, whereas 32 distinct recording-name prefixes precede the final recording token. No participant mapping is inferred.',
        'Features are acoustic measurements or summaries. The original ZIP also includes the separate telemonitoring release, packaged independently under its own accession.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
