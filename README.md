# Personal Expense Tracker

#### Video Demo: <PUT_YOUR_VIDEO_URL_HERE>

## Description

This project is a command-line personal expense tracker written in Python. It allows users to record income and expense transactions, store them persistently in a CSV file, view all transactions, and calculate the current balance.

The program is built using a modular design with separate functions for input handling, data storage, data loading, and financial calculations.

### Features

- Add income and expense transactions
- Store transactions in a CSV file
- View all saved transactions
- Calculate current balance
- Simple command-line interface (CLI)
- Automated tests using pytest

### Files

- `project.py`: Main program containing all core functions and CLI interface
- `test_project.py`: Unit tests for key functions using pytest
- `transactions.csv`: Auto-generated file used to store data (not included in submission)

### Design Choices

CSV was chosen as a lightweight storage solution to avoid external database dependencies. The project follows a modular structure to separate concerns:

- Input handling is separated from logic
- Business logic (balance calculation) is independent of UI
- File operations are isolated for easier testing

This design makes the program easier to maintain, test, and extend in the future.

### Future Improvements

- Add data filtering by category or date
- Improve input validation
- Add graphical charts for expenses
- Support database storage instead of CSV