from transactions_pipeline.transform import transform_transactions

def test_transform_transactions():
    
    transactions = [
        {
            "transaction_id": "TX001",
            "customer": " Ama Mensah ",
            "amount": "500",
            "transaction_date": "2026-12-01"
        },
        {
            "transaction_id": "TX002",
            "customer": " Kofi Asare ",
            "amount": "750",
            "transaction_date": "02/12/2026"
        }
    ]

    transformed_transactions = transform_transactions(transactions)

    asser