"""Opt-in end-to-end verification against a fresh official-source download."""

import os
from pathlib import Path
import shutil
import zipfile

import pandas as pd
import pytest

from real_data import build_dataset, load_dataset


DATASET_ID = "heart-failure-clinical-records-uci-519"
FOLDER = Path(__file__).resolve().parents[2] / "submissions" / DATASET_ID


@pytest.mark.skipif(os.environ.get("REAL_DATA_NETWORK_TESTS") != "1", reason="Set REAL_DATA_NETWORK_TESTS=1 to download from UCI")
def test_pilot_retains_every_original_value_and_source_order_without_submitted_data(tmp_path):
    submission = tmp_path / "submissions" / DATASET_ID
    submission.mkdir(parents=True)
    for name in ("dataset.py", f"{DATASET_ID}.md"):
        shutil.copyfile(FOLDER / name, submission / name)
    cache = tmp_path / "raw-cache"
    warehouse = tmp_path / "warehouse"
    package = build_dataset(submission / "dataset.py", cache_dir=cache, warehouse=warehouse)
    with zipfile.ZipFile(next(cache.rglob("source.zip"))) as archive:
        with archive.open("heart_failure_clinical_records_dataset.csv") as csv:
            expected = pd.read_csv(csv)
    table = package.table("records")
    assert table.shape == (299, 14)
    assert table["age"].eq(60.667).sum() == 2
    assert table["DEATH_EVENT"].value_counts().to_dict() == {0: 203, 1: 96}
    assert table["ejection_fraction"].sum() == 11387
    assert table["time"].min() == 4 and table["time"].max() == 285
    pd.testing.assert_frame_equal(table.drop(columns="_record_id"), expected, check_dtype=False, check_exact=True)
    assert table["_record_id"].tolist() == list(range(1, 300))
    assert not table.drop(columns="_record_id").duplicated().any()
    assert {path.name for path in submission.iterdir()} == {"dataset.py", f"{DATASET_ID}.md"}
    pd.testing.assert_frame_equal(load_dataset(DATASET_ID, version="1.0.0", warehouse=warehouse).table(), table)
