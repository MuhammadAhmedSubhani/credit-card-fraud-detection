# Credit Card Fraud Detection

A simple university Machine Learning project. It follows the eight stages given by the course teacher and uses **one final algorithm: Random Forest**.

The project is for learning and demonstration. It is not a production banking system.

## Project objective

Predict whether a credit-card transaction is:

- `0` — Legitimate
- `1` — Fraudulent

## Dataset

The project uses the ULB / Worldline Credit Card Fraud Detection dataset. It contains 284,807 transaction records and 31 columns: `Time`, `V1`–`V28`, `Amount`, and `Class`.

`V1`–`V28` are anonymized numerical features created using PCA. The dataset is already numerical; it has no text column to process.

See [DATASET.md](DATASET.md) for details and the download source.

## The eight project phases

1. **Data gathering:** Download the public dataset using `scripts/download_dataset.py`.
2. **Data loading:** Read the CSV using Pandas in `src/data_loader.py`.
3. **Data analysis (EDA):** View the first five rows, last five rows, statistical summary, and class counts in `src/eda.py`.
4. **Data preprocessing:** Remove duplicate records and rows with missing values in `src/data_preprocessing.py`.
5. **Data splitting:** Divide the prepared data into 80% training and 20% testing in `src/data_splitting.py`. Stratified sampling keeps the class ratio similar in both sets.
6. **Model training:** Train one Random Forest classifier in `src/train.py`.
7. **Model evaluation:** Check accuracy, precision, recall, F1-score, classification report, and confusion matrix in `src/model_evaluation.py`.
8. **Application phase:** Use the saved model in a small Flask application (`app.py`).

## Preprocessing decisions

The preprocessing module performs only the cleaning needed for this dataset:

- Remove exact duplicate records.
- Remove rows containing missing values.

**TF-IDF and stop-word removal are not used.** They are text-processing techniques, while this dataset contains numerical transaction features. `V1`–`V28` are already PCA-transformed numerical values.

**StandardScaler is not used.** Random Forest uses decision-tree splits and does not require feature scaling.

## Algorithms

The final application trains and uses only Random Forest with 100 trees (`n_estimators=100`). Logistic Regression and standalone Decision Tree were used only in the initial comparison that helped select Random Forest; they are not part of the current training code.

The initial comparison you supplied is preserved in `reports/model_comparison.csv`:

| Algorithm | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.9991 | 0.8267 | 0.6327 | 0.7168 |
| Decision Tree | 0.9991 | 0.7526 | 0.7449 | 0.7487 |
| **Random Forest** | **0.9996** | **0.9412** | **0.8163** | **0.8743** |

These are the values from the earlier comparison run, before the new duplicate/missing-row cleaning workflow. The new training run can produce different metrics because the prepared dataset and resulting split may differ.

## Repository structure

```text
credit-card-fraud-detection/
│
├── data/
│   ├── raw/creditcard.csv
│   └── processed/creditcard_clean.csv
│
├── models/
│   ├── model_bundle.joblib
│   └── demo_examples.json
│
├── reports/
│   ├── figures/confusion_matrix.png
│   ├── initial_model_comparison.csv
│   └── random_forest_evaluation.csv
│
├── scripts/
│   └── download_dataset.py
│
├── src/
│   ├── config.py
│   ├── data_loader.py
│   ├── eda.py
│   ├── data_preprocessing.py
│   ├── data_splitting.py
│   ├── train.py
│   ├── model_evaluation.py
│   └── predict.py
│
├── static/style.css
├── templates/index.html
├── tests/test_project.py
├── app.py
├── requirements.txt
├── DATASET.md
├── PROJECT_OVERVIEW.txt
└── VIVA_NOTES.md
```

## Run the project in VS Code on Windows

Run each command from the project root in the VS Code terminal.

### 1. Create and activate the virtual environment

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Use another installed Python version if Python 3.14 is not available.

### 2. Install packages

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Data gathering

```powershell
python scripts/download_dataset.py
```

### 4. Data loading

```powershell
python -m src.data_loader
```

### 5. Data analysis (EDA)

```powershell
python -m src.eda
```

### 6. Data preprocessing

```powershell
python -m src.data_preprocessing
```

This creates `data/processed/creditcard_clean.csv`.

### 7. Data splitting, model training, and evaluation

```powershell
python -m src.train
```

This command performs the 80/20 stratified split, trains Random Forest, evaluates it, and saves the model and results.

### 8. Application phase

```powershell
python app.py
```

Open `http://127.0.0.1:5000` in your browser. Use the example buttons to load a real held-out transaction from the test set, then submit it for prediction.

## Important evaluation terms

- **Accuracy:** Overall proportion of correct predictions.
- **Precision:** Of the transactions predicted as fraud, how many were actually fraud?
- **Recall:** Of the actual fraud transactions, how many did the model detect?
- **F1-score:** A combined measure of precision and recall.
- **Confusion matrix:** Shows true negatives, false positives, false negatives, and true positives.

Accuracy alone can be misleading because the dataset contains far more legitimate transactions than fraudulent ones.

## Limitations

This is a university project using a historical dataset with anonymized PCA features. It is not suitable for real banking decisions. Real deployment would need representative current data, security, privacy controls, monitoring, and additional validation.
