"""Command-line entry point: python -m expense_analyzer FILE [--budget category=amount ...]"""

import argparse
import sys
from decimal import Decimal, InvalidOperation

from .parser import ParseError, load_expenses
from .report import build_report


def parse_budget(text: str):
    """Turn 'food=5000' into ('food', Decimal('5000'))."""
    try:
        category, amount = text.split("=", 1)
        return category.strip().lower(), Decimal(amount)
    except (ValueError, InvalidOperation):
        raise argparse.ArgumentTypeError(f"budget must look like category=amount, got {text!r}")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="expense_analyzer", description="Summarise an expenses CSV file.")
    parser.add_argument("file", help="CSV file with columns date,category,description,amount")
    parser.add_argument("--budget", action="append", type=parse_budget, default=[],
                        help="total budget for a category, e.g. --budget food=5000 (repeatable)")
    args = parser.parse_args(argv)
    try:
        expenses = load_expenses(args.file)
    except (ParseError, OSError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    print(build_report(expenses, dict(args.budget)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
