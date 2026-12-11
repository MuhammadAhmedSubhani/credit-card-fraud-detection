"""Phase 2: Load the gathered CSV dataset."""
import pandas as pd

from src.config import DATA_FILE


def load_dataset(file_path=DATA_FILE):
    return pd.read_csv(file_path)


def main():
    data = load_dataset()
    print(f"Dataset loaded: {data.shape[0]:,} rows and {data.shape[1]} columns")


if __name__ == "__main__":
    main()
