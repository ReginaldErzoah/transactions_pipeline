def validate_transactions(
    transactions: list[dict[str, str]],
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:

    valid_transactions = []
    invalid_transactions = []

    required_fields = ["transaction_id", "customer", "amount", "transaction_date"]

    for transaction in transactions:
        if not all(
            field in transaction and transaction[field].strip()
            for field in required_fields
        ):
            invalid_transactions.append(transaction)
            continue

        try:
            amount = float(transaction["amount"])
        except ValueError:
            invalid_transactions.append(transaction)
            continue

        if amount <= 0:
            invalid_transactions.append(transaction)
            continue

        valid_transactions.append(transaction)

    return valid_transactions, invalid_transactions
