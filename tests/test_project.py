"""Small checks that do not need the large dataset to run."""
import unittest

from src.config import FEATURE_COLUMNS, REQUIRED_COLUMNS, TARGET_COLUMN


class ProjectStructureTests(unittest.TestCase):
    def test_expected_feature_count(self):
        self.assertEqual(len(FEATURE_COLUMNS), 30)

    def test_feature_names_and_target(self):
        self.assertEqual(FEATURE_COLUMNS[0], "Time")
        self.assertEqual(FEATURE_COLUMNS[-1], "Amount")
        self.assertEqual(TARGET_COLUMN, "Class")
        self.assertEqual(len(REQUIRED_COLUMNS), 31)

    def test_pca_feature_names(self):
        self.assertEqual(FEATURE_COLUMNS[1:29], [f"V{i}" for i in range(1, 29)])


if __name__ == "__main__":
    unittest.main()
