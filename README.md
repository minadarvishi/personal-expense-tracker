```markdown
# Personal Expense Tracker

#### Video Demo  
`<PUT_YOUR_VIDEO_URL_HERE>`

## Description
A simple command‑line **personal expense tracker** written in Python.  
This program allows users to record income and expenses, store them in a CSV file, view all transactions, and calculate the current balance.

## Features
- Add income and expense transactions  
- Store all records in `transactions.csv`  
- View all saved transactions  
- Calculate current balance  
- Simple CLI interface  
- Includes **pytest** unit tests

## Project Structure
```
project.py          # Main program
test_project.py     # Unit tests
transactions.csv    # Auto‑generated data file (not submitted)
```

## Functions
- `save_transaction()`
- `load_transactions()`
- `calculate_balance()`
- `get_transaction_input()`
- `main()`

## How to Run
```bash
python project.py
```

## Testing
```bash
pytest
```
```