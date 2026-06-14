from pathlib import Path
import pandas as pd


PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)


def load_data():

    data_path = (
        PROJECT_ROOT
        / "data"
        / "raw"
        / "bank-additional-full.csv"
    )

    df = pd.read_csv(
        data_path,
        sep=";"
    )

    return df