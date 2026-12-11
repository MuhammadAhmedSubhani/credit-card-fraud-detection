"""Phase 5: Split the prepared data into training and testing sets."""
from sklearn.model_selection import train_test_split

from src.config import FEATURE_COLUMNS, RANDOM_STATE, TARGET_COLUMN, TEST_SIZE


def split_data(data):
    X = data[FEATURE_COLUMNS]
    y = data[TARGET_COLUMN]

    return train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y,
    )
