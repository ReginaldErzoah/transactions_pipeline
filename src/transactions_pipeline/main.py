from pathlib import Path

from transactions_pipeline.extract import extract_transactions
from transactions_pipeline.validate import validate_transactions
from transactions_pipeline.transform import transform_transactions
from transactions_pipeline.load import load_transactions


def main():

    project_root = Path(__file__).resolve().parents[2]

    raw_file = project_root / "data" / "raw" / "transactions.csv"
    processed_file = (project_root / "data" / "processed" / "processed_transactions.csv")

    # Extract
    transactions = extract_transactions(raw_file)

    # Validate
    valid_transactions, invalid_transactions = validate_transactions(transactions)

    # Transform
    transformed_transactions = transform_transactions(valid_transactions)

    # Load
    load_transactions(transformed_transactions, processed_file)

    # Calculate summary
    total_value = sum(float(transaction["amount"]) for transaction in transformed_transactions)

    # Display summary
    print("\nPIPELINE EXECUTION SUMMARY")
    print("--------------------------")
    print(f"Total extracted: {len(transactions)}")
    print(f"Valid transactions: {len(valid_transactions)}")
    print(f"Rejected transactions: {len(invalid_transactions)}")
    print(f"Total transaction value: {total_value:.2f}")
    print(f"Output file: {processed_file}")


if __name__ == "__main__":
    main()
