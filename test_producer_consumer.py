"""
Unit tests for the producer_consumer module.

This test suite verifies that the ``run_producer_consumer`` function
correctly transfers items from a source list to a destination list using
concurrent producer and consumer threads. It ensures that the order of
items is preserved, that all items are processed, and that the
implementation works for multiple data types and empty sources.
"""

import unittest

from producer_consumer import run_producer_consumer


class TestProducerConsumer(unittest.TestCase):
    """Test cases for the run_producer_consumer function."""

    def test_integers(self) -> None:
        """The destination should match the integer source list."""
        source = list(range(10))
        result = run_producer_consumer(source)
        self.assertListEqual(result, source)

    def test_strings(self) -> None:
        """The destination should match the string source list."""
        source = ["apple", "banana", "cherry"]
        result = run_producer_consumer(source)
        self.assertListEqual(result, source)

    def test_empty(self) -> None:
        """An empty source should result in an empty destination."""
        source: list[int] = []
        result = run_producer_consumer(source)
        self.assertListEqual(result, source)


if __name__ == "__main__":
    unittest.main()