from datetime import datetime

def transform_transactions(transactions: list[dict[str,str]]) -> list[dict[str,str|float]]:

    transformed_transactions = []

    for transaction in transactions:

        date_object = datetime.strptime(transaction["transaction_date"], "%Y-%m-%d")

        transformed_transaction = {
            "transaction_id": transaction["transaction_id"].strip(),
            "customer": transaction["customer"].strip(),
            "amount": float(transaction["amount"]),
            "transaction_date": datetime.strftime(date_object,"%Y-%m-%d")
        }

        transformed_transactions.append(transformed_transaction)
    return transformed_transactions