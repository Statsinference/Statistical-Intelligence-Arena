# Online Video Characteristics and Transcoding Time Dataset

## Dataset overview

The release combines collected YouTube video characteristics and observed FFmpeg execution time and memory measurements on an Intel i7-3720QM. Repeated timing measurements across codec settings allow comparisons of execution time and memory use. This contribution packages the released tables.

### Data preview (first five rows)

First five source records from `transcoding_mesurment.tsv` in file order, loaded as `transcoding_runs`. Shown columns are the first five source fields. The source keeps several runs of the same input with different output settings.

| id | duration | codec | width | height |
| --- | --- | --- | --- | --- |
| 04t6-jw9czg | 130.35667 | mpeg4 | 176 | 144 |
| 04t6-jw9czg | 130.35667 | mpeg4 | 176 | 144 |
| 04t6-jw9czg | 130.35667 | mpeg4 | 176 | 144 |
| 04t6-jw9czg | 130.35667 | mpeg4 | 176 | 144 |
| 04t6-jw9czg | 130.35667 | mpeg4 | 176 | 144 |

## Origin and collection

| Item | Description and sources |
| --- | --- |
| **Original collection** | The release combines collected YouTube video characteristics and observed FFmpeg execution time and memory measurements on an Intel i7-3720QM. [Publisher record](https://archive.ics.uci.edu/dataset/335/online+video+characteristics+and+transcoding+time+dataset). |
| **Source version and coverage** | UCI accession 335 (the release page supplies a stable accession rather than a file version). See the [release page](https://archive.ics.uci.edu/dataset/335/online+video+characteristics+and+transcoding+time+dataset) and [original download](https://archive.ics.uci.edu/static/public/335/online+video+characteristics+and+transcoding+time+dataset.zip). The provider archive is cached as `source.zip`. The table map specifies the included files. |
| **Related data** | The video catalogue and the FFmpeg experiments share a video ID field. Both original files are preserved separately. |
| **People or units observed** | One timed FFmpeg run for input and output codec settings. |
| **Measurements and follow-up** | Transcoding runs repeat video IDs across output settings. The IDs provide a potential linkage to the video catalogue, whose IDs may repeat. |

## Data contents

**Source definition and field dictionary:** [dataset.py](dataset.py).

| Original file or archive member | Output table | Contents |
| --- | --- | --- |
| `source.zip` → `transcoding_mesurment.tsv` | `transcoding_runs` | 68,784 × 22. One timed FFmpeg run for input and output codec settings. |
| `source.zip` → `youtube_videos.tsv` | `videos` | 168,286 × 11. One provider record of a YouTube video. |

**Record identifiers and links.** `id` identifies the YouTube video and repeats in both tables. The catalogue has 25,489 distinct IDs and the experiment has 1,099, all present in the catalogue. An inner join on `id` alone produces 487,619 rows from 68,784 runs, since it pairs runs with multiple catalogue records. The package keeps the tables separate and adds a table-local `_record_id`.

### Preparation and data notes

**Upstream preparation.** The UCI file catalogue contains 168,286 rows, while its README describes a catalogue of about 1.6 million videos. Released units differ across columns. Catalogue bitrates are in kbit/s. Run bitrates are on a bit/s scale, consistent with the input size–duration relation and the published output bitrate settings. Resolution is in pixels, frame rates are in frames/s, frame-group sizes are in bytes, and durations and transcoding times are in seconds. UCI describes `umem` as memory allocated to the codec. The archive gives no memory unit or detail on whether `utime` measures CPU time or wall-clock time. [Archive and README](https://archive.ics.uci.edu/static/public/335/online+video+characteristics+and+transcoding+time+dataset.zip) · [Deneke’s dissertation](https://www.doria.fi/handle/10024/134552)

**This contribution.** Reads the named source files with their original row order and documented field names. For headerless files, the definition supplies column names.

**Checks and findings.**

- **`transcoding_runs`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.
- **`videos`** has 0 missing cells and 0 repeated full rows after applying the declared types and missing markers.

## Sharing and available materials

| Item | Details |
| --- | --- |
| **Access and reuse** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the provider. Cite Deneke (2014), Online Video Characteristics and Transcoding Time Dataset. UCI dataset DOI 10.24432/C58C9K. |
| **Documentation** | [Provider dataset page and documentation](https://archive.ics.uci.edu/dataset/335/online+video+characteristics+and+transcoding+time+dataset). |
| **Reader dependencies** | Shared `real_data` dependencies only. |

### How to build and load

Run from the repository root after installing the package in the [collection guide](../../../../../dgp-submissions/docs/REAL_DATA_PROBLEM.md#install-the-shared-tool).

```python
from real_data import build_dataset, load_dataset

build_dataset("website/data-submissions/real-data/submissions/online-video-transcoding-uci-335/dataset.py")
data = load_dataset("online-video-transcoding-uci-335", version="1.0.0")
for table in data.table_names:
    print(table, data.table(table).shape)
```
