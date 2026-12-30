from pathlib import Path
from transactions_pipeline.extract import extract_transactions

file_path = Path("data/raw/transactions.csv")

transactions = extract_transactions(file_path)

print(transactions)