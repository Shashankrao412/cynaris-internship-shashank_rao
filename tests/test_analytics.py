import unittest

import pandas as pd

from src.analytics import clean_sales


class CleanSalesTests(unittest.TestCase):
    def test_removes_invalid_and_duplicate_rows_and_calculates_revenue(self):
        source = pd.DataFrame(
            [
                ["A1", "2026-01-01", " mouse ", " accessories ", " north ", 2, 10],
                ["A1", "2026-01-01", "mouse", "accessories", "north", 2, 10],
                ["A2", "not-a-date", "keyboard", "office", "south", 1, 25],
                ["A3", "2026-01-03", "lamp", "office", "east", 0, 15],
            ],
            columns=[
                "transaction_id",
                "order_date",
                "product",
                "category",
                "region",
                "quantity",
                "unit_price",
            ],
        )

        result = clean_sales(source)

        self.assertEqual(len(result), 1)
        self.assertEqual(result.loc[0, "region"], "North")
        self.assertEqual(result.loc[0, "category"], "Accessories")
        self.assertEqual(result.loc[0, "revenue"], 20)

    def test_reports_missing_required_columns(self):
        with self.assertRaisesRegex(ValueError, "Missing required columns"):
            clean_sales(pd.DataFrame({"transaction_id": ["A1"]}))


if __name__ == "__main__":
    unittest.main()
