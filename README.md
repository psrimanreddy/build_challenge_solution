# Build Challenge Solution

This repository contains my solution to the _Build Challenge_ coding
assignments. The challenge requires implementing two separate tasks in
either Java or Python. I chose **Python** for its concise syntax and
rich standard library support for concurrency and data processing.

## Assignment 1 – Producer–Consumer

The first assignment implements a classic **producer–consumer pattern**
demonstrating thread synchronization using a custom blocking queue. The
solution lives in [`producer_consumer.py`](producer_consumer.py) and
includes:

- A `BlockingQueue` class backed by a `threading.Condition` that
  implements `put` and `get` methods with wait/notify semantics.
- `Producer` and `Consumer` classes that run in separate threads to
  transfer items from a source list to a destination list.
- A convenience function `run_producer_consumer` to orchestrate the
  threads and return the destination list once processing is complete.

### Running the example

You can run the producer–consumer example directly from the command
line to see the pattern in action:

```bash
python3 -c "from producer_consumer import run_producer_consumer; print(run_producer_consumer([1, 2, 3, 4, 5]))"
```

The output will be the transferred list:

```
[1, 2, 3, 4, 5]
```

### Tests

Unit tests for the producer–consumer implementation are provided in
[`test_producer_consumer.py`](test_producer_consumer.py). To run the
tests:

```bash
python3 -m unittest test_producer_consumer.py
```

## Assignment 2 – Sales Data Analysis

The second assignment demonstrates **functional programming** and data
aggregation on CSV data. The solution is implemented in
[`data_analysis.py`](data_analysis.py) and operates on the bundled
[`sales_data.csv`](sales_data.csv) sample dataset. Key features include:

- Reading sales transactions into a list of dictionaries.
- Aggregating total sales by product and customer using a functional
  style.
- Grouping sales by month and computing the **average order value**.
- Selecting the top N customers by revenue.

### Running the analysis

To execute the analysis and print all results to the console, run

```bash
python3 data_analysis.py
```

Sample output (truncated):

```
Total sales by product:
  Widget: $259.87
  Gadget: $119.96
  Thingamajig: $69.93

Total sales by customer:
  CustomerA: $159.93
  CustomerB: $109.93
  CustomerC: $129.92
  CustomerD: $49.98

Sales by month:
  2025-10: $149.94
  2025-11: $179.89
  2025-12: $119.93

Average order value: $44.98

Top customers:
  CustomerA: $159.93
  CustomerC: $129.92
  CustomerB: $109.93
```

### Tests

Unit tests for all analysis functions are provided in
[`test_data_analysis.py`](test_data_analysis.py). Execute them with:

```bash
python3 -m unittest test_data_analysis.py
```

## Project Structure

```
.
├── producer_consumer.py       # Assignment 1 implementation
├── test_producer_consumer.py  # Unit tests for assignment 1
├── data_analysis.py           # Assignment 2 implementation
├── sales_data.csv             # Sample dataset for assignment 2
├── test_data_analysis.py      # Unit tests for assignment 2
└── README.md                  # Project documentation
```

## Setup

This project requires **Python 3.8+**. No external dependencies are
needed—only the Python standard library is used. To set up the
environment and run the tests:

```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
python3 -m unittest discover .
```

## Submitting the Challenge

The final deliverable is a public GitHub repository containing this
source code, unit tests, and documentation. Ensure that all code
adheres to best practices, uses descriptive variable names, and is
appropriately commented. The instructions in this README provide the
necessary steps to run and verify the solution.