from transactions_pipeline.validate import validate_transactions


def test_validate_transactions():

    transactions = [
        {
            "transaction_id": "TX001",
            "customer": "Ama Mensah",
            "amount": "500",
            "transaction_date": "2026-12-01",
        },
        {
            "transaction_id": "TX002",
            "customer": "",
            "amount": "750",
            "transaction_date": "2026-12-02",
        },
        {"customer": "Yaw Boateng", "amount": "300", "transaction_date": "2026-12-03"},
        {
            "transaction_id": "TX004",
            "customer": "Abena Owusu",
            "amount": "abc",
            "transaction_date": "2026-12-04",
        },
        {
            "transaction_id": "TX005",
            "customer": "Kojo Mensah",
            "amount": "0",
            "transaction_date": "2026-12-05",
        },
        {
            "transaction_id": "TX006",
            "customer": "Akosua Addo",
            "amount": "-200",
            "transaction_date": "2026-12-06",
        },
        {
            "transaction_id": "TX007",
            "customer": "Kwame Osei",
            "amount": "450",
            "transaction_date": "   ",
        },
        {
            "transaction_id": "TX008",
            "customer": "Efua Arthur",
            "amount": "850",
            "transaction_date": "2026-12-08",
        },
    ]

    valid_transactions, invalid_transactions = validate_transactions(transactions)

    assert len(valid_transactions) == 2
    assert len(invalid_transactions) == 6

    assert invalid_transactions[0]["transaction_id"] == "TX002"
    assert valid_transactions[0]["customer"] == "Ama Mensah"

    valid_ids = [transaction["transaction_id"] for transaction in valid_transactions]
    assert valid_ids == ["TX001", "TX008"]

    invalid_ids = [
        transaction.get("transaction_id") for transaction in invalid_transactions
    ]
    assert invalid_ids == ["TX002", None, "TX004", "TX005", "TX006", "TX007"]
