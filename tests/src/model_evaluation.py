"""Phase 7: Evaluate the trained Random Forest model."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    f1_score,
    precision_score,
    recall_score,
)

from src.config import CONFUSION_MATRIX_FILE, METRICS_FILE


def evaluate_model(y_test, predictions):
    metrics = {
        "Model": "Random Forest",
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions, zero_division=0),
        "Recall": recall_score(y_test, predictions, zero_division=0),
        "F1-Score": f1_score(y_test, predictions, zero_division=0),
    }

    print("\nMODEL EVALUATION")
    for name, value in metrics.items():
        if name != "Model":
            print(f"{name}: {value:.4f}")

    print("\nCLASSIFICATION REPORT")
    print(
        classification_report(
            y_test,
            predictions,
            labels=[0, 1],
            target_names=["Legitimate", "Fraud"],
            zero_division=0,
        )
    )

    METRICS_FILE.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([metrics]).to_csv(METRICS_FILE, index=False)

    matrix = confusion_matrix(y_test, predictions, labels=[0, 1])
    CONFUSION_MATRIX_FILE.parent.mkdir(parents=True, exist_ok=True)
    display = ConfusionMatrixDisplay(
        confusion_matrix=matrix,
        display_labels=["Legitimate", "Fraud"],
    )
    display.plot(values_format="d", colorbar=False)
    plt.title("Random Forest Confusion Matrix")
    plt.tight_layout()
    plt.savefig(CONFUSION_MATRIX_FILE, dpi=150)
    plt.close()

    print(f"Evaluation saved to: {METRICS_FILE}")
    print(f"Confusion matrix saved to: {CONFUSION_MATRIX_FILE}")
    return metrics
