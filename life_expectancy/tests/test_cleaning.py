"""Tests for the cleaning module"""

import pytest

from pathlib import Path
from tempfile import NamedTemporaryFile
from unittest.mock import patch

import pandas as pd

from life_expectancy.cleaning import clean_data, load_data, save_data


@pytest.mark.parametrize(
    "raw_data", ["raw_loaded_data", "raw_loaded_data_json"], indirect=True
)
def test_clean_data(raw_data, pt_life_expectancy_expected):
    """Run the `clean_data` function and compare the output to the expected output"""
    df = clean_data(raw_data)
    with NamedTemporaryFile() as tmpf:
        p = Path(tmpf.name)

        save_data(df, path=p)
        pt_life_expectancy_actual = pd.read_csv(p)
        pd.testing.assert_frame_equal(
            pt_life_expectancy_actual, pt_life_expectancy_expected
        )


def test_load_data_loads():
    df = load_data()
    assert isinstance(df, pd.DataFrame)
    assert len(df)
    assert dict(df.dtypes) == {
        "unit": "str",
        "sex": "str",
        "age": "str",
        "region": "str",
        "year": "int64",
        "value": "str",
    }


def test_clean_data_cleans(raw_loaded_data):
    df = clean_data(raw_loaded_data)
    assert str(df["value"].dtype) == "Float64"


def test_save_data_saves(raw_loaded_data):
    p = Path(".")

    with patch.object(pd.DataFrame, "to_csv", autospec=True) as mock_to_csv:
        save_data(raw_loaded_data, path=p)

    mock_to_csv.assert_called_once_with(raw_loaded_data, p, index=False)
