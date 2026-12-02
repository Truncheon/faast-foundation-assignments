"""Pytest configuration file"""

import pandas as pd
import pytest

from life_expectancy.cleaning import load_data, DATA_FOLDER

from . import FIXTURES_DIR


@pytest.fixture(scope="session")
def pt_life_expectancy_expected() -> pd.DataFrame:
    """Fixture to load the expected output of the cleaning script"""
    return pd.read_csv(FIXTURES_DIR / "pt_life_expectancy_expected.csv")


@pytest.fixture(scope="function")
def raw_loaded_data():
    return load_data()


@pytest.fixture(scope="function")
def raw_loaded_data_json():
    return load_data(DATA_FOLDER / "eurostat_life_expect.json")


@pytest.fixture
def raw_data(request: pytest.FixtureRequest):
    return request.getfixturevalue(request.param)
