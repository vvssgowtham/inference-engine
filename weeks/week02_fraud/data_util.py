from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

DATA_PATH = Path(__file__).parent / "data" / "creditcard.csv"


def split(df):
    X = df.drop(columns=["Class"])
    y = df["Class"]
    return train_test_split(X, y, test_size=0.2, stratify=y, random_state=24)


def load_split():
    return split(pd.read_csv(DATA_PATH))
