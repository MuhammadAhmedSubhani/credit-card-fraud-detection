"""Use the saved Random Forest model for a transaction prediction."""
import json

import pandas as pd
from joblib import load

from src.config import MODEL_FILE, SAMPLES_FILE


def load_model_bundle():
    return load(MODEL_FILE)


def predict_transaction(values):
    bundle = load_model_bundle()
    row = pd.DataFrame(
        [[float(values[column]) for column in bundle["feature_columns"]]],
        columns=bundle["feature_columns"],
    )
    prediction = int(bundle["model"].predict(row)[0])
    return prediction, bundle["model_name"]


def load_demo_examples():
    if not SAMPLES_FILE.exists():
        return {}
    with SAMPLES_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)
