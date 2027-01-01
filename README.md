# Transactions Pipeline

A simple Python data engineering practice project that extracts transaction records from a CSV file, validates and transforms the data, and loads the cleaned records into a new CSV file.

Data used is a synthetic data designed to depict real world occurrances for practice purposes only.

## Project Overview

The pipeline processes transaction data through four main stages:

1. **Extract:** Reads transaction records from the raw CSV file.
2. **Validate:** Checks required fields and ensures transaction amounts are numeric and greater than zero. Invalid records are rejected.
3. **Transform:** Cleans customer names, converts transaction amounts to numeric values, and standardises transaction dates.
4. **Load:** Writes the validated and transformed records into a processed CSV file.

The pipeline also displays an execution summary containing the total number of extracted, valid, and rejected transactions, as well as the total value of valid transactions.

## Project Structure

```text
transactions_pipeline/
├── data/
│   ├── raw/
│   │   └── transactions.csv
│   └── processed/
│       └── processed_transactions.csv
├── src/
│   └── transactions_pipeline/
│       ├── __init__.py
│       ├── extract.py
│       ├── validate.py
│       ├── transform.py
│       ├── load.py
│       └── main.py
├── tests/
│   ├── test_extract.py
│   ├── test_validate.py
│   ├── test_transform.py
│   └── test_load.py
├── logs/
├── pyproject.toml
└── README.md
```

## Technologies Used

- Python
- CSV module
- pathlib
- pytest
- uv

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd transactions_pipeline
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Run the pipeline

```bash
uv run python -m transactions_pipeline.main
```

### 4. Run tests

```bash
uv run pytest -v
```

## Output

The processed transaction records are saved to:

```text
data/processed/processed_transactions.csv
```

The pipeline also prints an execution summary to the terminal.

## Project Objective

This project was built to practise Python programming and fundamental data engineering concepts, including:

- Building modular Python applications.
- Working with CSV files.
- Extracting and validating data.
- Transforming and cleaning records.
- Loading processed data.
- Writing unit tests with pytest.
- Organising a Python project using the `src` layout.

This is a foundational project in my journey towards building reliable data pipelines and developing deeper skills in Data Engineering and DataOps.