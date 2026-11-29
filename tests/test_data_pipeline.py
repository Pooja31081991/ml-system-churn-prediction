import pandas as pd

from src.data_pipeline import (
    load_data,
    split_data
)

def test_split_data():

    df = load_data(
        "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
    )

    df = df.head(200)

    X_train, X_valid, X_test, y_train, y_valid, y_test = split_data(df)

    total = (
        len(X_train)
        + len(X_valid)
        + len(X_test)
    )

    assert total == 200