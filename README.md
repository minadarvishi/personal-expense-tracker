# Personal Expense Tracker

#### Video Demo: https://drive.google.com/file/d/1Dc4YwSVeJ4IwE5SfSokqSL2JuN5n94Ys/view?usp=drivesdk

## Description

Personal Expense Tracker is a command-line application written in Python that helps users record and manage their personal finances. The program allows users to add income and expense transactions, save them to a CSV file, display previously saved records, and calculate their current balance.

The project was designed as a simple financial management tool that can run entirely in the terminal without requiring any external database or graphical interface. All transaction data is stored in a CSV file named `transactions.csv`, making the data easy to inspect and portable between systems.

The main goal of this project was to practice working with Python functions, file handling, CSV data processing, loops, conditionals, and automated testing. The application is organized into multiple functions, each with a single responsibility. The `save_transaction()` function handles writing data to the CSV file, while `load_transactions()` reads existing records and returns them as a list. The `calculate_balance()` function processes transaction data and calculates the user's current balance based on income and expense entries. User input is collected through `get_transaction_input()`, and the overall menu system is managed by the `main()` function.

For testing, the project uses pytest. Separate unit tests verify transaction saving, transaction loading, and balance calculation. This helps ensure that the core functionality behaves correctly and remains reliable when changes are made.

I chose CSV as the storage format because it is simple, lightweight, and does not require additional dependencies. Although a database such as SQLite could provide more advanced features, CSV was sufficient for the scope of this project and kept the implementation easy to understand.

This project demonstrates the use of modular programming, file persistence, automated testing, and command-line user interaction in Python.

## Features

* Add income and expense transactions
* Store all records in `transactions.csv`
* View all saved transactions
* Calculate current balance
* Simple CLI interface
* Includes **pytest** unit tests

## Project Structure

* `project.py` - Main program
* `test_project.py` - Unit tests
* `transactions.csv` - Auto-generated data file

## Functions

* `save_transaction()`
* `load_transactions()`
* `calculate_balance()`
* `get_transaction_input()`
* `main()`

## How to Run

python project.py

## Testing

pytest
