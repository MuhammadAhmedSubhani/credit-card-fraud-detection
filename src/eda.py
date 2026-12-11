"""Phase 3: Basic exploratory data analysis using Pandas."""
from src.data_loader import load_dataset


def analyze_data(data):
    print("\nTOP 5 ROWS")
    print(data.head())

    print("\nBOTTOM 5 ROWS")
    print(data.tail())

    print("\nBASIC STATISTICAL SUMMARY")
    print(data.describe().round(2))

    print("\nTRANSACTION COUNTS")
    print(data["Class"].value_counts().rename(index={0: "Legitimate", 1: "Fraud"}))


if __name__ == "__main__":
    analyze_data(load_dataset())
