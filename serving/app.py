from fastapi import FastAPI

import pandas as pd

import joblib

from serving.schemas import CustomerFeatures

app = FastAPI()

model = joblib.load(
    "artifacts/model.joblib"
)

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }

@app.post("/predict")
def predict(
    customer: CustomerFeatures
):

    data = pd.DataFrame(
        [customer.model_dump()]
    )

    probability = (
        model.predict_proba(data)[0][1]
    )

    prediction = int(
        probability > 0.5
    )

    return {

        "churn_probability":
            round(
                probability,
                4
            ),

        "prediction":
            prediction
    }