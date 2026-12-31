import csv
from pathlib import Path
import pytest

from transactions_pipeline.extract import extract_transactions


def test_extract_transactions(tmp_path: Path):

    file_path = tmp_path / "transactions.csv"

    fieldnames = ["transaction_id", "customer", "amount", "transaction_date"]

    with file_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerow(
            {
                "transaction_id": "TX001",
                "customer": "Ama Mensah",
                "amount": "500",
                "transaction_date": "2026-12-01",
            }
        )
        writer.writerow(
            {
                "transaction_id": "TX002",
                "customer": "Kofi Asare",
                "amount": "750",
                "transaction_date": "2026-12-02",
            }
        )

    transactions = extract_transactions(file_path)

    assert len(transactions) == 2
    assert transactions[0]["transaction_id"] == "TX001"
    assert transactions[1]["customer"] == "Kofi Asare"


def test_extract_empty(tmp_path: Path):

    file_path = tmp_path / "empty.csv"

    fieldnames = ["transaction_id", "customer", "amount", "transaction_date"]

    with file_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames)

        writer.writeheader()

        transactions = extract_transactions(file_path)

        assert len(transactions) == 0
        assert transactions == []


def test_extract_missing(tmp_path: Path):

    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        file_path.open("r", encoding="utf-8", newline="")
