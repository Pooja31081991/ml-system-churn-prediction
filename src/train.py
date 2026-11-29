import joblib
import pandas as pd

from data_pipeline import (
    load_data,
    split_data
)

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder
)

from sklearn.ensemble import RandomForestClassifier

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

cat_cols = X_train.select_dtypes(
    include="object"
).columns

num_cols = X_train.select_dtypes(
    exclude="object"
).columns

numeric_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="median")
    ),
    (
        "scaler",
        StandardScaler()
    )
])

categorical_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="most_frequent")
    ),
    (
        "encoder",
        OneHotEncoder(
            handle_unknown="ignore"
        )
    )
])

preprocessor = ColumnTransformer([
    (
        "num",
        numeric_pipeline,
        num_cols
    ),
    (
        "cat",
        categorical_pipeline,
        cat_cols
    )
])

model = RandomForestClassifier(
    n_estimators=300,
    class_weight="balanced",
    random_state=42
)

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", model)
])

pipeline.fit(
    X_train,
    y_train
)

joblib.dump(
    pipeline,
    "artifacts/model.joblib"
)

print("Model Saved")