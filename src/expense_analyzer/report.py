"""Plain-text report formatting."""

from decimal import Decimal

from . import analysis


def money(value: Decimal) -> str:
    """Format a Decimal as 1,234.50."""
    return f"{value:,.2f}"


def build_report(expenses, budgets=None) -> str:
    """Build the full text report."""
    if not expenses:
        return "No expenses found."
    lines = [f"Expenses: {len(expenses)}   Total: {money(analysis.total(expenses))}", "", "By category"]
    for category, amount in analysis.by_category(expenses).items():
        lines.append(f"  {category:<12}{money(amount):>12}")
    lines += ["", "By month"]
    for month, amount in analysis.by_month(expenses).items():
        lines.append(f"  {month:<12}{money(amount):>12}")
    lines += ["", "Top 3 expenses"]
    for e in analysis.top_expenses(expenses, 3):
        lines.append(f"  {e.day}  {e.description:<22}{money(e.amount):>10}")
    if budgets:
        lines += ["", "Over budget"]
        over = analysis.over_budget(expenses, budgets)
        if over:
            for category, extra in over.items():
                lines.append(f"  {category:<12} over by {money(extra)}")
        else:
            lines.append("  none")
    return "\n".join(lines)
