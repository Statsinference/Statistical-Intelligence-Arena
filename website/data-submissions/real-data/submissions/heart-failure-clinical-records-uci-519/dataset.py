"""UCI 519 source package: retain every recorded patient and clinical field."""

from real_data.schema import DatasetDefinition, Download, Field, TableSpec, read_csv_table


DATASET = DatasetDefinition(
    dataset_id="heart-failure-clinical-records-uci-519",
    version="1.0.0",
    title="Heart Failure Clinical Records — Faisalabad Cohort",
    description=(
        "Clinical records of 299 patients with heart failure in Faisalabad, Pakistan, "
        "collected during April–December 2015. One row per patient, with clinical "
        "measurements, observed follow-up duration and death status."
    ),
    homepage="https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records",
    license="CC-BY-4.0",
    license_url="https://creativecommons.org/licenses/by/4.0/",
    citation=(
        "Heart Failure Clinical Records, UCI Machine Learning Repository, doi:10.24432/C5Z89R. "
        "Original study: Ahmad et al. (2017), Survival analysis of heart failure patients: "
        "A case study, PLOS ONE, doi:10.1371/journal.pone.0181001."
    ),
    download_description=(
        "Download the public ZIP from UCI dataset 519 and read "
        "heart_failure_clinical_records_dataset.csv. The package includes the complete "
        "299-row, 13-column release in its original order."
    ),
    downloads=(
        Download(
            name="source.zip",
            url="https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip",
        ),
    ),
    tables=(
        TableSpec(
            name="records",
            source_file="source.zip",
            archive_member="heart_failure_clinical_records_dataset.csv",
            description="One patient per source record; the release supplies no patient identifier.",
            expected_rows=299,
            fields=(
                Field("age", "number", "Age; fractional values are retained.", unit="years"),
                Field("anaemia", "integer", "Anaemia, described as haematocrit below 36%.", codes={0: "no", 1: "yes"}),
                Field("creatinine_phosphokinase", "integer", "Blood creatinine phosphokinase; unit as reported by UCI.", unit="mcg/L"),
                Field("diabetes", "integer", "Recorded diabetes status.", codes={0: "no", 1: "yes"}),
                Field("ejection_fraction", "integer", "Ejection fraction.", unit="percent"),
                Field("high_blood_pressure", "integer", "Recorded hypertension; diagnostic threshold is undocumented.", codes={0: "no", 1: "yes"}),
                Field("platelets", "number", "Blood platelet count; unit as reported by UCI.", unit="kiloplatelets/mL"),
                Field("serum_creatinine", "number", "Serum creatinine concentration.", unit="mg/dL"),
                Field("serum_sodium", "integer", "Serum sodium concentration.", unit="mEq/L"),
                Field("sex", "integer", "Recorded sex.", codes={0: "woman", 1: "man"}),
                Field("smoking", "integer", "Recorded smoking status.", codes={0: "no", 1: "yes"}),
                Field("time", "integer", "Observed follow-up duration, interpreted with DEATH_EVENT.", unit="days"),
                Field("DEATH_EVENT", "integer", "Status at the end of observed follow-up.", codes={0: "censored", 1: "death observed"}),
            ),
        ),
    ),
    notes=(
        "Original names, column order, row order and numeric values are retained; only explicit numeric typing and _record_id are added.",
        "_record_id is the one-based CSV record position within this package version. It is not a patient identifier or a link across releases.",
        "The source supplies no patient/hospital identifiers, sampling weights, measurement dates or follow-up start dates. time is a duration in days.",
        "The study describes the clinical characteristics as baseline; exact measurement timing and censoring reasons are undocumented.",
        "Repeated laboratory values are retained. Their origin as measurements, replacements or rounding is undocumented; no missingness is inferred from them.",
        "Units and binary code meanings follow UCI and Chicco and Jurman (2020), https://pmc.ncbi.nlm.nih.gov/articles/PMC6998201/. No unit conversion is performed.",
        "Collection details follow Ahmad et al. (2017), https://doi.org/10.1371/journal.pone.0181001.",
    ),
)


def read_tables(paths):
    """Read source cells literally; the shared builder applies the declared types."""
    return {spec.name: read_csv_table(paths, spec) for spec in DATASET.tables}
