"""Phase 4: Clean the numeric transaction dataset."""
from src.config import PROCESSED_DATA_FILE
from src.data_loader import load_dataset


def clean_data(data):
    """Remove repeated rows and rows containing missing values."""
    return data.drop_duplicates().dropna().reset_index(drop=True)


def main():
    data = load_dataset()
    clean = clean_data(data)

    PROCESSED_DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(PROCESSED_DATA_FILE, index=False)

    print(f"Rows before cleaning: {len(data):,}")
    print(f"Rows after cleaning:  {len(clean):,}")
    print(f"Cleaned dataset saved to: {PROCESSED_DATA_FILE}")


if __name__ == "__main__":
    main()
