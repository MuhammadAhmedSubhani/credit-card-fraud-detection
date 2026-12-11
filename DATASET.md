# Dataset information

## Dataset selected

**Credit Card Fraud Detection — ULB / Worldline**

- Original Kaggle page: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
- Public CSV mirror used by the download script: https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv
- Original research collaboration: Worldline and the Machine Learning Group at Université Libre de Bruxelles (ULB).

## What is in the dataset?

| Item | Details |
|---|---|
| Transactions | 284,807 |
| Legitimate transactions | 284,315 |
| Fraudulent transactions | 492 |
| Columns | 31 |
| Input features | Time, V1–V28, Amount |
| Target | Class |
| Class 0 | Legitimate transaction |
| Class 1 | Fraudulent transaction |

The data represents European cardholder transactions from two days in September 2013. `V1` through `V28` are anonymized Principal Component Analysis (PCA) features. Their original business meanings are not provided. `Time` is the elapsed time in seconds from the first transaction, and `Amount` is the transaction amount.

Fraud cases make up about 0.172% of all records. This is called **class imbalance**: one class is much more common than the other. A model can achieve high accuracy by predicting legitimate for almost everything, so this project also checks precision, recall, F1-score, and the confusion matrix.

## Download

From the project root, run:

```bash
python scripts/download_dataset.py
```

The script downloads the public CSV mirror into `data/raw/creditcard.csv`. The file is around 150 MB and is intentionally not included in the project ZIP or Git repository.

If the automatic mirror is unavailable, open the original Kaggle page, download the dataset, extract `creditcard.csv`, and place it here:

```text
data/raw/creditcard.csv
```

Use the dataset for educational/research purposes and follow the dataset publisher's terms. Do not publish the raw transaction file in your own repository.
