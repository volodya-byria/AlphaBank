def filter_by_state(transactions, state="EXECUTED"):
    if not transactions:
        return []

    filtered = []
    for transaction in transactions:
        if transaction.get("state") == state:
            filtered.append(transaction)
    return filtered


def get_date(transaction):
    return transaction["date"]


def sort_by_date(transactions, reverse=False):
    return sorted(transactions, key=get_date, reverse=reverse)


transactions = [
    {"state": "EXECUTED", "amount": 100, "date": "2023-10-01"},
    {"state": "PENDING", "amount": 200, "date": "2023-10-02"},
    {"state": "EXECUTED", "amount": 300, "date": "2023-10-03"},
]

print(filter_by_state(transactions))
print(sort_by_date(transactions, reverse=True))
