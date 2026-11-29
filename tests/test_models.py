import joblib
import pandas as pd

def test_model_load():

    model = joblib.load(
        "artifacts/model.joblib"
    )

    assert model is not None