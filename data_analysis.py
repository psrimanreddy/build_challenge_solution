"""
data_analysis.py
----------------

This module provides functions to perform basic sales data analysis on a CSV
file. The goal is to demonstrate functional programming concepts such as
mapping, filtering, grouping, and reducing using native Python constructs.

The dataset is expected to have the following columns:

``date,customer,product,quantity,price``

Each row represents a sales transaction. The analysis functions compute
aggregated metrics such as total sales by product, total sales by customer,
sales by month, and the average order value.

Usage:

    from data_analysis import (read_sales_data, total_sales_by_product,
                               total_sales_by_customer, sales_by_month,
                               average_order_value)

    data = read_sales_data('sales_data.csv')
    print(total_sales_by_product(data))

When executed as a script, the module reads the included ``sales_data.csv``
file and prints the results of all analyses to standard output.
"""

from __future__ import annotations

import csv
import itertools
from collections import defaultdict
from datetime import datetime
from functools import reduce
from pathlib import Path
from typing import Dict, Iterable, List, Tuple


def read_sales_data(file_path: str) -> List[Dict[str, str]]:
    """Read sales data from a CSV file.

    Args:
        file_path: Path to the CSV file containing sales records.

    Returns:
        A list of dictionaries where each dictionary represents a row in the
        CSV file with keys ``date``, ``customer``, ``product``, ``quantity``, and ``price``.
    """
    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        return [row for row in reader]


def _to_sales_amount(record: Dict[str, str]) -> float:
    """Compute the total sales amount for a single record.

    The sales amount is ``quantity * price`` where both fields are strings
    in the input. This helper function converts them to numeric types
    before multiplying.

    Args:
        record: A sales record dictionary.

    Returns:
        The total amount for the record.
    """
    quantity = float(record["quantity"])
    price = float(record["price"])
    return quantity * price


def total_sales_by_product(data: Iterable[Dict[str, str]]) -> Dict[str, float]:
    """Calculate total sales (revenue) by product.

    Args:
        data: An iterable of sales records.

    Returns:
        A dictionary mapping product names to the sum of sales amounts.
    """
    totals: Dict[str, float] = defaultdict(float)
    for record in data:
        product = record["product"]
        totals[product] += _to_sales_amount(record)
    return dict(totals)


def total_sales_by_customer(data: Iterable[Dict[str, str]]) -> Dict[str, float]:
    """Calculate total sales (revenue) by customer.

    Args:
        data: An iterable of sales records.

    Returns:
        A dictionary mapping customer names to the sum of sales amounts.
    """
    totals: Dict[str, float] = defaultdict(float)
    for record in data:
        customer = record["customer"]
        totals[customer] += _to_sales_amount(record)
    return dict(totals)


def sales_by_month(data: Iterable[Dict[str, str]]) -> Dict[str, float]:
    """Aggregate total sales by month (YYYY-MM).

    Args:
        data: An iterable of sales records.

    Returns:
        A dictionary mapping a ``YYYY-MM`` string to total sales for that month.
    """
    totals: Dict[str, float] = defaultdict(float)
    for record in data:
        # Parse the date and extract year-month
        date = datetime.strptime(record["date"], "%Y-%m-%d").strftime("%Y-%m")
        totals[date] += _to_sales_amount(record)
    return dict(totals)


def average_order_value(data: Iterable[Dict[str, str]]) -> float:
    """Compute the average value of all orders.

    The average order value is the total revenue divided by the number of
    transactions. If there are no transactions, zero is returned.

    Args:
        data: An iterable of sales records.

    Returns:
        The average order value as a float.
    """
    amounts = list(map(_to_sales_amount, data))
    total = sum(amounts)
    count = len(amounts)
    return total / count if count else 0.0


def top_n_customers(data: Iterable[Dict[str, str]], n: int = 3) -> List[Tuple[str, float]]:
    """Return the top N customers by total sales.

    Args:
        data: An iterable of sales records.
        n: Number of top customers to return.

    Returns:
        A list of ``(customer, total_sales)`` tuples sorted by total_sales in
        descending order.
    """
    totals = total_sales_by_customer(data)
    return sorted(totals.items(), key=lambda kv: kv[1], reverse=True)[:n]


def print_analysis_results(data: List[Dict[str, str]]) -> None:
    """Print the results of all analyses to the console.

    Args:
        data: The list of sales records to analyze.
    """
    print("Total sales by product:")
    for product, total in total_sales_by_product(data).items():
        print(f"  {product}: ${total:.2f}")
    print()
    print("Total sales by customer:")
    for customer, total in total_sales_by_customer(data).items():
        print(f"  {customer}: ${total:.2f}")
    print()
    print("Sales by month:")
    for month, total in sales_by_month(data).items():
        print(f"  {month}: ${total:.2f}")
    print()
    avg = average_order_value(data)
    print(f"Average order value: ${avg:.2f}")
    print()
    print("Top customers:")
    for customer, total in top_n_customers(data):
        print(f"  {customer}: ${total:.2f}")


def _default_data_path() -> Path:
    """Return the default path to the bundled sample sales data CSV."""
    return Path(__file__).with_name("sales_data.csv")


def main() -> None:
    """Entry point when running this module as a script."""
    data_path = _default_data_path()
    data = read_sales_data(str(data_path))
    print_analysis_results(data)


if __name__ == "__main__":
    main()