import joblib

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    f1_score,
    average_precision_score
)

from data_pipeline import (
    load_data,
    split_data
)

df = load_data(
    "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

(
    X_train,
    X_valid,
    X_test,
    y_train,
    y_valid,
    y_test
) = split_data(df)

model = joblib.load(
    "artifacts/model.joblib"
)

preds = model.predict(X_test)

probs = model.predict_proba(
    X_test
)[:,1]

print(
    classification_report(
        y_test,
        preds
    )
)

print(
    "PR-AUC:",
    average_precision_score(
        y_test,
        probs
    )
)

print(
    confusion_matrix(
        y_test,
        preds
    )
)