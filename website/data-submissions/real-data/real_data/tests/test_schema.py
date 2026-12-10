"""Data fidelity at the raw-table / standardized-table boundary."""

import pandas as pd
import pytest
import zipfile

from real_data.schema import Field, TableSpec, normalize_table, read_csv_table


def spec(*fields, **kwargs):
    return TableSpec(
        name="records", source_file="source.csv", description="One observation",
        fields=fields, **kwargs,
    )


def test_fractional_values_row_order_and_repeated_observations_are_retained():
    raw = pd.DataFrame({"age": ["75", "60.667", "60.667"], "person": ["001", "002", "002"]})
    table = spec(Field("age", "number", "Age", unit="years"), Field("person", "string", "Person ID"))
    result = normalize_table(raw, table)
    assert result.to_dict("list") == {
        "_record_id": [1, 2, 3], "age": [75.0, 60.667, 60.667], "person": ["001", "002", "002"],
    }
    assert str(result["age"].dtype) == "Float64"


def test_missing_tokens_are_explicit_and_none_is_a_literal_category(tmp_path):
    source = tmp_path / "source.csv"
    source.write_text("test,age\nNone,?\nNormal,60.667\n", encoding="utf-8")
    table = spec(
        Field("test", "string", "Test result"),
        Field("age", "number", "Age", missing_values=("?",), nullable=True),
    )
    raw = read_csv_table({"source.csv": source}, table)
    result = normalize_table(raw, table)
    assert result["test"].tolist() == ["None", "Normal"]
    assert pd.isna(result.loc[0, "age"])
    assert result.loc[1, "age"] == 60.667


@pytest.mark.parametrize("value", ["60.667", "not-a-number", "NaN", "inf", "9223372036854775808"])
def test_invalid_integer_values_are_not_truncated_or_replaced_by_null(value):
    with pytest.raises(ValueError, match="age"):
        normalize_table(pd.DataFrame({"age": [value]}), spec(Field("age", "integer", "Age")))


def test_numeric_identifiers_retain_integer_precision():
    result = normalize_table(
        pd.DataFrame({"id": ["9007199254740993"]}), spec(Field("id", "integer", "Identifier")),
    )
    assert result.loc[0, "id"] == 9007199254740993


def test_unknown_enum_value_is_rejected():
    with pytest.raises(ValueError, match="status"):
        normalize_table(pd.DataFrame({"status": ["2"]}), spec(Field("status", "integer", "Status", codes={0: "no", 1: "yes"})))


@pytest.mark.parametrize("data", [{"age": ["1"], "extra": ["x"]}, {"other": ["1"]}])
def test_schema_mismatch_cannot_silently_drop_or_invent_columns(data):
    with pytest.raises(ValueError, match="columns"):
        normalize_table(pd.DataFrame(data), spec(Field("age", "number", "Age")))


def test_missing_nonnullable_value_is_rejected():
    with pytest.raises(ValueError, match="age"):
        normalize_table(pd.DataFrame({"age": [""]}), spec(Field("age", "number", "Age", missing_values=("",))))


def test_duplicate_headers_and_ragged_records_are_rejected(tmp_path):
    source = tmp_path / "source.csv"
    table = spec(Field("age", "number", "Age"))
    for contents in ["age,age\n1,2\n", "age\n1,2\n"]:
        source.write_text(contents, encoding="utf-8")
        with pytest.raises(ValueError):
            read_csv_table({"source.csv": source}, table)


def test_expected_row_count_is_checked():
    with pytest.raises(ValueError, match="rows"):
        normalize_table(pd.DataFrame({"age": ["1"]}), spec(Field("age", "number", "Age"), expected_rows=2))


def test_reserved_record_id_and_unsupported_types_are_rejected():
    with pytest.raises(ValueError, match="_record_id"):
        spec(Field("_record_id", "integer", "Source ID"))
    with pytest.raises(ValueError, match="type"):
        Field("value", "mystery", "Unsupported")


def test_embedded_crlf_is_preserved_and_not_misread_as_a_missing_token(tmp_path):
    contents = b'comment\r\n"a\r\nb"\r\n'
    source = tmp_path / "source.csv"
    source.write_bytes(contents)
    field = Field("comment", "string", "Literal comment", nullable=True, missing_values=("a\nb",))
    plain = normalize_table(read_csv_table({"source.csv": source}, spec(field)), spec(field))
    archive = tmp_path / "source.zip"
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("source.csv", contents)
    zipped_spec = TableSpec("records", "source.zip", "Literal comments", (field,), archive_member="source.csv")
    zipped = normalize_table(read_csv_table({"source.zip": archive}, zipped_spec), zipped_spec)
    assert plain["comment"].tolist() == ["a\r\nb"]
    pd.testing.assert_frame_equal(plain, zipped)


@pytest.mark.parametrize("value", ["1e-400", "9007199254740993", "0.10000000000000001"])
def test_float_conversion_rejects_silent_underflow_and_precision_loss(value):
    with pytest.raises(ValueError, match="precision"):
        normalize_table(pd.DataFrame({"value": [value]}), spec(Field("value", "number", "Measurement")))


@pytest.mark.parametrize("value", ["1__2", "_3_", "+_4", "1_2.0"])
@pytest.mark.parametrize("kind", ["integer", "number"])
def test_malformed_numeric_tokens_are_not_repaired(value, kind):
    with pytest.raises(ValueError, match="value"):
        normalize_table(pd.DataFrame({"value": [value]}), spec(Field("value", kind, "Measurement")))


def test_valid_decimal_and_exponent_integer_forms_are_supported():
    result = normalize_table(pd.DataFrame({"value": ["1.0", "-1e2", "+2", " 3 "]}),
                             spec(Field("value", "integer", "Measurement")))
    assert result["value"].tolist() == [1, -100, 2, 3]
