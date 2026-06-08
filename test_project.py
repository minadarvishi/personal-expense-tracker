from project import calculate_balance , load_transactions , save_transaction
import os



def test_calculate_balance_basic():
    data = [
        ["2026-01-01", "income", "100", "Job", "Salary"],
        ["2026-01-02", "expense", "40", "Food", "Lunch"]
    ]

    assert calculate_balance(data) == 60


def test_load_transactions_empty():
    if os.path.exists("transactions.csv"):
        os.remove("transactions.csv")

    assert load_transactions() == []


def test_save_transaction_creates_file():
    if os.path.exists("transactions.csv"):
        os.remove("transactions.csv")

    save_transaction("2026-01-01", "income", "100", "Job", "Salary")

    data = load_transactions()

    assert len(data) == 1
    assert data[0][1] == "income"
    assert data[0][2] == "100"