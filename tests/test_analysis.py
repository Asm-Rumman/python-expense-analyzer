from datetime import date
from decimal import Decimal

from expense_analyzer import analysis
from expense_analyzer.models import Expense


def make():
    d = Decimal
    return [
        Expense(date(2026, 1, 3), "food", "a", d("100")),
        Expense(date(2026, 1, 9), "food", "b", d("50.5")),
        Expense(date(2026, 2, 1), "rent", "c", d("400")),
    ]


def test_total():
    assert analysis.total(make()) == Decimal("550.5")
    assert analysis.total([]) == Decimal("0")


def test_by_category_sorted_desc():
    assert list(analysis.by_category(make()).items()) == [("rent", Decimal("400")), ("food", Decimal("150.5"))]


def test_by_month():
    assert analysis.by_month(make()) == {"2026-01": Decimal("150.5"), "2026-02": Decimal("400")}


def test_top_expenses():
    assert [e.description for e in analysis.top_expenses(make(), 2)] == ["c", "a"]


def test_over_budget():
    result = analysis.over_budget(make(), {"food": Decimal("100"), "rent": Decimal("500")})
    assert result == {"food": Decimal("50.5")}
