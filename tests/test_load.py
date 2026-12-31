import csv
from pathlib import Path
from transactions_pipeline.load import load_transactions


def test_load_transactions(tmp_path: Path):

    file_path = tmp_path / "transactions.csv"

    transactions = [
        {
            "transaction_id": "TX001",
            "customer": "Ama Mensah",
            "amount": 500.0,
            "transaction_date": "2026-12-01",
        },
        {
            "transaction_id": "TX002",
            "customer": "Kofi Asare",
            "amount": 750.0,
            "transaction_date": "2026-12-02",
        },
    ]

    load_transactions(transactions, file_path)

    loaded_transactions = []

    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for record in reader:
            loaded_transactions.append(record)

    assert len(loaded_transactions) == 2
    assert loaded_transactions[0]["transaction_id"] == "TX001"
    assert loaded_transactions[0]["customer"] == "Ama Mensah"
    assert loaded_transactions[1]["customer"] == "Kofi Asare"
