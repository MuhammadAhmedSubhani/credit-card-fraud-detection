"""Small Flask interface for testing a single transaction."""
from flask import Flask, render_template, request

from src.config import FEATURE_COLUMNS
from src.predict import load_demo_examples, predict_transaction

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    form_values = {column: "0" for column in FEATURE_COLUMNS}
    examples = load_demo_examples()
    model_name = None

    if request.method == "POST":
        try:
            for column in FEATURE_COLUMNS:
                raw_value = request.form.get(column, "").strip()
                if raw_value == "":
                    raise ValueError(f"Please enter a value for {column}.")
                number = float(raw_value)
                if column == "Amount" and number < 0:
                    raise ValueError("Amount cannot be negative.")
                form_values[column] = raw_value

            prediction, model_name = predict_transaction(form_values)
            result = {
                "class": prediction,
                "label": "Fraudulent transaction" if prediction == 1 else "Legitimate transaction",
            }
        except ValueError as exc:
            error = str(exc)
        except FileNotFoundError as exc:
            error = str(exc)
        except Exception as exc:
            error = f"Could not make prediction: {exc}"

    return render_template(
        "index.html",
        feature_columns=FEATURE_COLUMNS,
        form_values=form_values,
        result=result,
        error=error,
        model_name=model_name,
        examples=examples,
    )


if __name__ == "__main__":
    print("Starting Credit Card Fraud Detection demo...")
    print("Open http://127.0.0.1:5000 in your browser.")
    app.run(host="127.0.0.1", port=5000, debug=True)
