import csv 
import os


def save_transaction(date, t_type, amount, category, description):
    file_exists = os.path.exists("transactions.csv")

    with open("transactions.csv", "a") as f:
        if not file_exists:
            f.write("date,type,amount,category,description\n")
        f.write(f"{date},{t_type},{amount},{category},{description}\n")
            

def load_transactions():
    transactions = []

    if not os.path.exists("transactions.csv"):
        return []

    with open("transactions.csv", "r") as f:
        reader=csv.reader(f)

        next(reader)  # skip header

        for row in reader:
            transactions.append(row)

    return transactions


def calculate_balance(transactions):

    balance = 0

    for row in transactions:
        amount_int = int(row[2])

        if row[1] == "expense":
            balance -= amount_int
        elif row[1] == "income":
            balance += amount_int

    return balance


def get_transaction_input():

    date = input("Date (2026-01-01): ")
    t_type = input("Type (income/expense): ")
    amount = input("Amount: ")
    category = input("Category: ")
    description = input("Description: ")

    return date, t_type, amount, category, description


def main():
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add transaction")
        print("2. Show balance")
        print("3. Show transactions")
        print("4. Exit")

        choice = input("Choose an option: ")

        match choice:
            case "1":
                data = get_transaction_input()
                save_transaction(*data)

            case "2":
                transactions = load_transactions()
                balance = calculate_balance(transactions)
                print(f"\n💰 Current Balance: {balance}\n")

            case "3":
                transactions = load_transactions()
                
                if not transactions:
                    print("No transactions found.")
                else :
                    for date, t_type, amount, category, description in transactions:
                        print(f"{date} | {t_type} | {amount} | {category} | {description}")

            case "4":
                break


if __name__ == "__main__":
    main()



        