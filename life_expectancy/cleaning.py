from pathlib import Path

import pandas as pd

from life_expectancy.region import Region

DATA_FOLDER = Path(__file__).parent / "data"


def _raw_load_data_based_on_filetype(p: Path):
    match p.suffix:
        case ".csv":
            return pd.read_csv(p)
        case ".tsv":
            return pd.read_csv(p, sep="\t")
        case ".json":
            return pd.read_json(p)

    raise NotImplementedError


def load_data(
    path: Path = DATA_FOLDER / "eu_life_expectancy_raw.tsv",
    region: Region = Region.PT,
):

    df = _raw_load_data_based_on_filetype(path)
    print(df)

    BIG_COLUMN = "unit,sex,age,geo\\time"
    NEW_COLS = ["unit", "sex", "age", "region"]

    df[NEW_COLS] = pd.DataFrame(df[BIG_COLUMN].apply(lambda x: x.split(",")).tolist())

    df = (
        df[df["region"] == region.value]
        .drop(columns=[BIG_COLUMN])
        .melt(id_vars=NEW_COLS, var_name="year", value_name="value")
    )
    df["year"] = df["year"].apply(lambda x: int(x.rstrip()))

    return df


def clean_data(df: pd.DataFrame):

    def _safe_float_cast(x):
        for c in [" ", "e", "p", "b", ":"]:
            x = x.replace(c, "")

        if x == "":
            return pd.NA

        return float(x)

    df["value"] = df["value"].apply(_safe_float_cast).astype("Float64")
    df.dropna(subset=["value"], inplace=True)

    return df


def save_data(df: pd.DataFrame, path=DATA_FOLDER / "pt_life_expectancy.csv"):
    df.to_csv(path, index=False)
