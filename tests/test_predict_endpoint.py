from fastapi.testclient import TestClient

from serving.app import app

client = TestClient(app)

def test_predict():

    payload = {
    
        "gender": "Male",
        "SeniorCitizen": 0,
        "Partner": "Yes",  
        "Dependents": "No",
        "tenure": 24,
        "PhoneService": "Yes",
        "MultipleLines": "No",
        "InternetService": "DSL",
        "OnlineSecurity": "No",  
        "OnlineBackup": "Yes",   
        "DeviceProtection": "No",
        "TechSupport": "No",
        "StreamingTV": "No",
        "StreamingMovies": "No",
        "Contract": "One year",   
        "PaperlessBilling": "Yes",
        "PaymentMethod": "Bank transfer (automatic)",
        "MonthlyCharges": 70.0,
        "TotalCharges": 1500.0
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    body = response.json()

    assert "prediction" in body

    assert "churn_probability" in body