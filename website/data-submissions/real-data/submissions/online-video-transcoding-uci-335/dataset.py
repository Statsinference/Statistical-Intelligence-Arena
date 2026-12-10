"""Build the documented source release from its public publisher file."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table

TRANSCODING_RUNS_FIELDS = (
    Field('id', 'string', 'YouTube video identifier for the input. An ID can occur in multiple runs.'),
    Field('duration', 'number', 'Input video duration.', unit='s'),
    Field('codec', 'string', 'Input video codec.'),
    Field('width', 'integer', 'Input frame width.', unit='pixels'),
    Field('height', 'integer', 'Input frame height.', unit='pixels'),
    Field('bitrate', 'integer', 'Input bitrate. The published values are consistent with eight times size divided by duration.', unit='bit/s'),
    Field('framerate', 'number', 'Input frame rate.', unit='frames/s'),
    Field('i', 'integer', 'Count of I frames.'),
    Field('p', 'integer', 'Count of P frames.'),
    Field('b', 'integer', 'Count of B frames.'),
    Field('frames', 'integer', 'Number of frames.'),
    Field('i_size', 'integer', 'Total size of the input I-frames.', unit='bytes'),
    Field('p_size', 'integer', 'Total size of the input P-frames.', unit='bytes'),
    Field('b_size', 'integer', 'Total size of the input B-frames.', unit='bytes'),
    Field('size', 'integer', 'Total input video size in the source record.', unit='bytes'),
    Field('o_codec', 'string', 'Output codec.'),
    Field('o_bitrate', 'integer', 'Output bitrate setting. Published values match the study’s settings expressed in bits per second.', unit='bit/s'),
    Field('o_framerate', 'number', 'Output frame rate setting.', unit='frames/s'),
    Field('o_width', 'integer', 'Output frame width setting.', unit='pixels'),
    Field('o_height', 'integer', 'Output frame height setting.', unit='pixels'),
    Field('umem', 'integer', 'Total memory allocated to the codec during transcoding, as defined by UCI. The release does not specify its unit.'),
    Field('utime', 'number', 'Total transcoding time as reported. The release does not distinguish wall-clock and CPU time.', unit='s'),
)

VIDEOS_FIELDS = (
    Field('id', 'string', 'YouTube video identifier. The catalogue can contain several records for one ID.'),
    Field('duration', 'integer', 'Video duration.', unit='s'),
    Field('bitrate', 'integer', 'Combined audio and video bitrate in the catalogue.', unit='kbit/s'),
    Field('bitrate(video)', 'integer', 'Video stream bitrate in the catalogue.', unit='kbit/s'),
    Field('height', 'integer', 'Frame height.', unit='pixels'),
    Field('width', 'integer', 'Frame width.', unit='pixels'),
    Field('frame rate', 'number', 'Reported video frame rate.', unit='frames/s'),
    Field('frame rate(est.)', 'number', 'Estimated video frame rate.', unit='frames/s'),
    Field('codec', 'string', 'Video codec.'),
    Field('category', 'string', 'YouTube video category.'),
    Field('url', 'string', 'Historical media URL as present in the source file.'),
)

DATASET = DatasetDefinition(
    dataset_id='online-video-transcoding-uci-335',
    version='1.0.0',
    title='Online Video Characteristics and Transcoding Time Dataset',
    description='The release combines collected YouTube video characteristics and observed FFmpeg execution time and memory measurements on an Intel i7-3720QM.',
    homepage='https://archive.ics.uci.edu/dataset/335/online+video+characteristics+and+transcoding+time+dataset',
    license='CC BY 4.0',
    license_url='https://creativecommons.org/licenses/by/4.0/',
    citation='Deneke (2014), Online Video Characteristics and Transcoding Time Dataset. UCI dataset DOI 10.24432/C58C9K',
    download_description='UCI accession 335 (the release page supplies a stable accession rather than a file version). Retrieve the provider file at https://archive.ics.uci.edu/static/public/335/online+video+characteristics+and+transcoding+time+dataset.zip.',
    downloads=(
        Download(name='source.zip', url='https://archive.ics.uci.edu/static/public/335/online+video+characteristics+and+transcoding+time+dataset.zip'),
    ),
    tables=(
        TableSpec(
            name='transcoding_runs',
            source_file='source.zip',
            description='One timed FFmpeg run for input and output codec settings.',
            fields=TRANSCODING_RUNS_FIELDS,
            expected_rows=68784,
            archive_member='transcoding_mesurment.tsv',
            delimiter='\t',
        ),
        TableSpec(
            name='videos',
            source_file='source.zip',
            description='One provider record of a YouTube video.',
            fields=VIDEOS_FIELDS,
            expected_rows=168286,
            archive_member='youtube_videos.tsv',
            delimiter='\t',
        ),
    ),
    notes=(
        'The catalogue has 168,286 rows and 25,489 distinct IDs. The 68,784 transcoding runs cover 1,099 distinct IDs, all found in the catalogue. Joining the two released tables by id alone yields 487,619 rows. The provider gives no unique row key shared by both files.',
    ),
)


def read_tables(paths):
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
