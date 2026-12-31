from transactions_pipeline.transform import transform_transactions


def test_transform_transactions():

    transactions = [
        {
            "transaction_id": "TX001",
            "customer": " Ama Mensah ",
            "amount": "500",
            "transaction_date": "2026-12-01",
        },
        {
            "transaction_id": "TX002",
            "customer": " Kofi Asare ",
            "amount": "750",
            "transaction_date": "02/12/2026",
        },
    ]

    transformed_transactions = transform_transactions(transactions)

    assert len(transformed_transactions) == 2

    assert transformed_transactions[0]["customer"] == "Ama Mensah"
    assert transformed_transactions[0]["amount"] == 500.0

    assert transformed_transactions[1]["customer"] == "Kofi Asare"
    assert transformed_transactions[1]["amount"] == 750.0
    assert transformed_transactions[1]["transaction_date"] == "2026-12-02"
