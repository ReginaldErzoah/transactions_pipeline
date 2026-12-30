import csv
from pathlib import Path

file_path = Path("data/raw/transactions.csv")

def extract_transactions(file_path:Path) -> list[dict[str,str]]:
    transactions = []

    with file_path.open("r",encoding="utf-8",newline="") as file:
        reader = csv.DictReader(file)

        for record in reader:
            transactions.append(record)

    return transactions