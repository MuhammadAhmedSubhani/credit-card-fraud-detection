"""Project paths and dataset column names."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "raw" / "creditcard.csv"
PROCESSED_DATA_FILE = PROJECT_ROOT / "data" / "processed" / "creditcard_clean.csv"
MODEL_FILE = PROJECT_ROOT / "models" / "model_bundle.joblib"
SAMPLES_FILE = PROJECT_ROOT / "models" / "demo_examples.json"
METRICS_FILE = PROJECT_ROOT / "reports" / "random_forest_evaluation.csv"
CONFUSION_MATRIX_FILE = PROJECT_ROOT / "reports" / "figures" / "confusion_matrix.png"

FEATURE_COLUMNS = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount"]
TARGET_COLUMN = "Class"
REQUIRED_COLUMNS = FEATURE_COLUMNS + [TARGET_COLUMN]
RANDOM_STATE = 42
TEST_SIZE = 0.20
