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


print(load_transactions())