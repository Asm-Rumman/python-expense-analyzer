# python-expense-analyzer

A small command-line tool that reads a CSV file of personal expenses and prints a clear summary: totals by category and by month, the largest expenses, and which categories went over a budget you set.

This is a learning project written to practise clean Python structure, `Decimal` money handling and `pytest` testing.

## Problem it solves

Spreadsheet exports of spending are easy to collect but tedious to summarise by hand. This tool turns a plain CSV into a readable report in one command, and refuses bad data with an error that tells you exactly which line to fix.

## Features

- Reads CSV files with columns `date,category,description,amount`
- Totals per category (largest first) and per month (calendar order)
- Top 3 single expenses
- Optional budgets per category: `--budget food=5000`
- Exact money arithmetic with `decimal.Decimal` (no floating point rounding surprises)
- Friendly errors for bad dates, bad or negative amounts, empty categories and missing columns

## Tech stack

- Python 3.9+ (standard library only)
- pytest for tests

## Project structure

<pre>
python-expense-analyzer/
  src/expense_analyzer/
    __init__.py      package version
    __main__.py      enables python -m expense_analyzer
    models.py        Expense dataclass
    parser.py        CSV reading and validation
    analysis.py      totals, grouping, budgets
    report.py        text report formatting
    cli.py           argument parsing and entry point
  tests/             pytest tests for parser, analysis and CLI
  data/sample_expenses.csv
  docs/csv-format.md
  requirements.txt
</pre>

## Setup

<pre>
git clone https://github.com/Asm-Rumman/python-expense-analyzer.git
cd python-expense-analyzer
python3 -m pip install -r requirements.txt
</pre>

## Usage

<pre>
PYTHONPATH=src python3 -m expense_analyzer data/sample_expenses.csv --budget food=5000 --budget books=3000
</pre>

Example output (described): the first line shows `Expenses: 10   Total: 16,371.25`. Then a "By category" table lists food (6,731.25) first, followed by utilities, books, transport and entertainment. A "By month" table shows 2026-10, 2026-11 and 2026-12. "Top 3 expenses" lists the textbook, the electricity bill and the groceries. Finally "Over budget" says food is over by 1,731.25 and books is over by 200.00.

If the file is missing or a row is invalid, the program prints `error: ...` to standard error and exits with code 1.

## Running the tests

<pre>
python3 -m pytest -q
</pre>

There are 14 tests covering row parsing, error cases, the analysis functions and the command-line interface. They all pass at the time of writing.

## Limitations and next steps

- One currency, no conversion; amounts are just numbers
- Budgets are totals for the whole file, not per month
- Output is plain text only; CSV or JSON export would be a good addition
- Possible next steps: per-month budgets, a `--month` filter, a simple bar chart in the terminal

## Licence

No licence has been chosen yet; this is a personal learning project.
