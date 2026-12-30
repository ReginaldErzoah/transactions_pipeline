import csv
from pathlib import Path

def extract_transactions(file_path: Path) -> list[dict[str,str]]:
    with file_path.open("r",encoding="utf-8",newline="") as file:
        reader = csv.DictReader(file)
        transactions = []

        for record in reader:
            transactions.append(record)

    return transactions
