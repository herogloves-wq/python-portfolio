# Python Scripting Portfolio

Two small, AI-assisted practice projects for learning Python. Both use the Python standard library and include sample input and output.

## Ticket Total Calculator

[`ticket_calculator.py`](ticket_calculator.py) asks for the price per ticket and the number of tickets. It checks both inputs and displays the total to two decimal places.

```text
> python ticket_calculator.py
Price per ticket? 120
How many tickets? 5
Total cost: 600.00
```

The price must be nonnegative. Use a decimal point for cents. The quantity must be a positive whole number.

## CSV Expense Summary

[`csv_expenses.py`](csv_expenses.py) adds up expenses by category and prints the grand total. Try it with [`sample_expenses.csv`](sample_expenses.csv), which contains fictional data.

```text
> python csv_expenses.py sample_expenses.csv
Groceries: 25.90
Supplies: 12.00
Transit: 6.50
Grand total: 44.40
```

The UTF-8 CSV must start with the header `category,amount`. Use matching capitalization to group rows into the same category, and use a decimal point for amounts with cents.

## Run on Windows

Open a terminal in this folder and run one of the commands above without the `>` prompt. If your Python installation uses `py`, replace `python` with `py`.
