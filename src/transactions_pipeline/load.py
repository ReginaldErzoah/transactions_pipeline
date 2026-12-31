import csv
from pathlib import Path


def load_transactions(
    transactions: list[dict[str, str | float]], file_path: Path
) -> None:

    fieldnames = ["transaction_id", "customer", "amount", "transaction_date"]

    with file_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(transactions)
