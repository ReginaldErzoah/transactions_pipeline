from datetime import datetime


def standardise_date(date_value: str) -> str:
    try:
        date_object = datetime.strptime(date_value, "%Y-%m-%d")
    except ValueError:
        date_object = datetime.strptime(date_value, "%d/%m/%Y")

    return date_object.strftime("%Y-%m-%d")


def transform_transactions(
    transactions: list[dict[str, str]],
) -> list[dict[str, str | float]]:

    transformed_transactions = []

    for transaction in transactions:
        transformed_transaction = {
            "transaction_id": transaction["transaction_id"].strip(),
            "customer": transaction["customer"].strip(),
            "amount": float(transaction["amount"]),
            "transaction_date": standardise_date(transaction["transaction_date"]),
        }

        transformed_transactions.append(transformed_transaction)

    return transformed_transactions
