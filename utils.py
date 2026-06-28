import joblib
import pandas as pd
from datetime import datetime
import hashlib
import json

# Load models
risk_model = joblib.load("../risk_model.pkl")
claim_model = joblib.load("../claim_model.pkl")

def preprocess_input(data: dict, model):
    df = pd.DataFrame([data])

    categorical_cols = [
        "gender",
        "city",
        "insurance_provider",
        "department",
        "visit_type"
    ]

    df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

    df = df.reindex(columns=model.feature_names_in_, fill_value=0)

    # Missing handling
    if "approved_amount" in df.columns:
        df["approved_amount"] = df["approved_amount"].fillna(0)

    if "payment_days" in df.columns:
        df["payment_days"] = df["payment_days"].fillna(0)

    return df

def log_prediction(data, prediction, model_name):
    record = {
        "timestamp": datetime.utcnow().isoformat(),
        "model": model_name,
        "input": data,
        "prediction": prediction,
        "hash": hashlib.md5(json.dumps(data).encode()).hexdigest()
    }

    with open("logs/predictions.jsonl", "a") as f:
        f.write(json.dumps(record) + "\n")