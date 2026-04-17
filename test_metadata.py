import unittest
import pandas as pd
import os

class TestDatasetIntegrity(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.metadata_file = "dataset_metadata.csv"
        if os.path.exists(cls.metadata_file):
            cls.df = pd.read_csv(cls.metadata_file)
        else:
            cls.df = None

    def test_csv_exists(self):
        self.assertIsNotNone(self.df, "The metadata CSV file was not found.")

    def test_binary_consistency(self):

        mismatches = self.df[
            ((self.df['label_str'] == 'basura') & (self.df['label_int'] != 1)) |
            ((self.df['label_str'] == 'limpia') & (self.df['label_int'] != 0))
        ]
        self.assertEqual(len(mismatches), 0, f"Found {len(mismatches)} logical mapping errors.")

    def test_naming_convention(self):
        mask = self.df['filename'].str.startswith('basura')
        incorrect_labels = self.df[mask & (self.df['label_int'] != 1)]
        self.assertEqual(len(incorrect_labels), 0, "Naming convention mismatch found.")

    def test_no_null_values(self):
        self.assertFalse(self.df.isnull().values.any(), "The dataset contains null/empty values.")

if __name__ == '__main__':
    print("🚀 Running exhaustive Data Integrity Tests...")
    unittest.main()