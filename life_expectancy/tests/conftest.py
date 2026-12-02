"""Pytest configuration file"""

import pandas as pd
import pytest

from life_expectancy.cleaning import load_data

from . import FIXTURES_DIR, OUTPUT_DIR


@pytest.fixture(scope="session")
def pt_life_expectancy_expected() -> pd.DataFrame:
    """Fixture to load the expected output of the cleaning script"""
    return pd.read_csv(FIXTURES_DIR / "pt_life_expectancy_expected.csv")


@pytest.fixture(scope="session")
def raw_loaded_data():
    return load_data()
