"""Read expenses from CSV files with clear error reporting."""

import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

from .models import Expense

REQUIRED_COLUMNS = ("date", "category", "description", "amount")


class ParseError(ValueError):
    """Raised when a CSV file or row cannot be understood."""


def parse_row(row: dict, line_no: int) -> Expense:
    """Convert one CSV row (a dict) into an Expense."""
    try:
        day = datetime.strptime(row["date"].strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ParseError(f"line {line_no}: bad date {row['date']!r}, expected YYYY-MM-DD")
    try:
        amount = Decimal(row["amount"].strip())
    except InvalidOperation:
        raise ParseError(f"line {line_no}: bad amount {row['amount']!r}")
    if amount < 0:
        raise ParseError(f"line {line_no}: amount must not be negative")
    category = row["category"].strip().lower()
    if not category:
        raise ParseError(f"line {line_no}: category is empty")
    return Expense(day, category, row["description"].strip(), amount)


def load_expenses(path) -> list:
    """Load all expenses from a CSV file. Raises ParseError on the first bad row."""
    path = Path(path)
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ParseError("missing column(s): " + ", ".join(missing))
        # Line 1 is the header, so data starts at line 2.
        return [parse_row(row, i) for i, row in enumerate(reader, start=2)]
