"""Phases 5–7: Split data, train Random Forest, and evaluate it."""
import json

from joblib import dump
from sklearn.ensemble import RandomForestClassifier

from src.config import (
    FEATURE_COLUMNS,
    MODEL_FILE,
    PROCESSED_DATA_FILE,
    RANDOM_STATE,
    SAMPLES_FILE,
)
from src.data_loader import load_dataset
from src.data_splitting import split_data
from src.model_evaluation import evaluate_model


def create_model():
    return RandomForestClassifier(
        n_estimators=100,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )


def save_demo_examples(X_test, y_test):
    examples = {}
    for class_value, name in [(0, "legitimate"), (1, "fraudulent")]:
        row = X_test[y_test == class_value].iloc[0]
        examples[name] = {
            "actual_class": class_value,
            "values": {column: float(row[column]) for column in FEATURE_COLUMNS},
        }

    SAMPLES_FILE.parent.mkdir(parents=True, exist_ok=True)
    with SAMPLES_FILE.open("w", encoding="utf-8") as file:
        json.dump(examples, file, indent=2)


def main():
    print("DATA LOADING")
    data = load_dataset(PROCESSED_DATA_FILE)
    print(f"Prepared records: {len(data):,}")

    print("\nDATA SPLITTING")
    X_train, X_test, y_train, y_test = split_data(data)
    print(f"Training records: {len(X_train):,}")
    print(f"Testing records:  {len(X_test):,}")

    print("\nMODEL TRAINING: RANDOM FOREST")
    model = create_model()
    model.fit(X_train, y_train)

    MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)
    dump(
        {
            "model": model,
            "feature_columns": FEATURE_COLUMNS,
            "model_name": "Random Forest",
        },
        MODEL_FILE,
    )
    print(f"Model saved to: {MODEL_FILE}")

    predictions = model.predict(X_test)
    print("\nMODEL EVALUATION")
    evaluate_model(y_test, predictions)

    save_demo_examples(X_test, y_test)
    print(f"Demo examples saved to: {SAMPLES_FILE}")
    print("\nTraining and evaluation complete. Next: python app.py")


if __name__ == "__main__":
    main()
