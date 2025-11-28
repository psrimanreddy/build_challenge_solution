"""
Unit tests for the data_analysis module.

This test suite exercises the aggregation functions defined in
``data_analysis.py`` using the bundled sample CSV. It verifies that
results are correctly computed for total sales by product and customer,
sales by month, average order value, and the list of top N customers.
"""

import unittest
from pathlib import Path

from data_analysis import (
    read_sales_data,
    total_sales_by_product,
    total_sales_by_customer,
    sales_by_month,
    average_order_value,
    top_n_customers,
)


class TestDataAnalysis(unittest.TestCase):
    """Test cases for sales data analysis functions."""

    @classmethod
    def setUpClass(cls) -> None:
        # Load the sample dataset once for all tests
        data_path = Path(__file__).with_name("sales_data.csv")
        cls.data = read_sales_data(str(data_path))

    def test_total_sales_by_product(self) -> None:
        expected = {
            "Widget": 259.87,
            "Gadget": 119.96,
            "Thingamajig": 69.93,
        }
        result = total_sales_by_product(self.data)
        for product, expected_total in expected.items():
            self.assertAlmostEqual(result.get(product, 0), expected_total, places=2)

    def test_total_sales_by_customer(self) -> None:
        expected = {
            "CustomerA": 159.93,
            "CustomerB": 109.93,
            "CustomerC": 129.92,
            "CustomerD": 49.98,
        }
        result = total_sales_by_customer(self.data)
        for customer, expected_total in expected.items():
            self.assertAlmostEqual(result.get(customer, 0), expected_total, places=2)

    def test_sales_by_month(self) -> None:
        expected = {
            "2025-10": 149.94,
            "2025-11": 179.89,
            "2025-12": 119.93,
        }
        result = sales_by_month(self.data)
        for month, expected_total in expected.items():
            self.assertAlmostEqual(result.get(month, 0), expected_total, places=2)

    def test_average_order_value(self) -> None:
        expected_average = 44.98  # rounded to two decimals
        result = average_order_value(self.data)
        self.assertAlmostEqual(result, expected_average, places=2)

    def test_top_n_customers(self) -> None:
        expected_top = [
            ("CustomerA", 159.93),
            ("CustomerC", 129.92),
            ("CustomerB", 109.93),
        ]
        result = top_n_customers(self.data, n=3)
        # Compare names and totals with tolerance
        self.assertEqual([customer for customer, _ in result], [c for c, _ in expected_top])
        for (_, total), (_, expected_total) in zip(result, expected_top):
            self.assertAlmostEqual(total, expected_total, places=2)


if __name__ == "__main__":
    unittest.main()