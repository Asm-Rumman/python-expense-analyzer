"""Summaries over a list of Expense objects."""

from collections import defaultdict
from decimal import Decimal


def total(expenses) -> Decimal:
    """Sum of all amounts."""
    return sum((e.amount for e in expenses), Decimal("0"))


def by_category(expenses) -> dict:
    """Total per category, largest first."""
    sums = defaultdict(Decimal)
    for e in expenses:
        sums[e.category] += e.amount
    return dict(sorted(sums.items(), key=lambda kv: (-kv[1], kv[0])))


def by_month(expenses) -> dict:
    """Total per YYYY-MM, in calendar order."""
    sums = defaultdict(Decimal)
    for e in expenses:
        sums[e.month] += e.amount
    return dict(sorted(sums.items()))


def top_expenses(expenses, n=3) -> list:
    """The n largest single expenses."""
    return sorted(expenses, key=lambda e: e.amount, reverse=True)[:n]


def over_budget(expenses, budgets) -> dict:
    """Return {category: overspend} for categories whose total exceeds its budget."""
    result = {}
    for category, spent in by_category(expenses).items():
        limit = budgets.get(category)
        if limit is not None and spent > limit:
            result[category] = spent - limit
    return result
