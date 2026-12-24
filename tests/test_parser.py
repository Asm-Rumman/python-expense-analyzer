from decimal import Decimal

import pytest

from expense_analyzer.parser import ParseError, load_expenses, parse_row


def test_parse_row_ok():
    e = parse_row({"date": "2026-01-05", "category": " Food ", "description": "Tea", "amount": "12.5"}, 2)
    assert e.category == "food"
    assert e.amount == Decimal("12.5")
    assert e.month == "2026-01"


@pytest.mark.parametrize("row,fragment", [
    ({"date": "05/01/2026", "category": "a", "description": "", "amount": "1"}, "bad date"),
    ({"date": "2026-01-05", "category": "a", "description": "", "amount": "abc"}, "bad amount"),
    ({"date": "2026-01-05", "category": "a", "description": "", "amount": "-4"}, "negative"),
    ({"date": "2026-01-05", "category": " ", "description": "", "amount": "4"}, "category is empty"),
])
def test_parse_row_errors(row, fragment):
    with pytest.raises(ParseError) as err:
        parse_row(row, 7)
    assert fragment in str(err.value)
    assert "line 7" in str(err.value)


def test_load_expenses_sample(tmp_path):
    f = tmp_path / "e.csv"
    f.write_text("date,category,description,amount\n2026-01-01,food,Rice,100\n")
    assert len(load_expenses(f)) == 1


def test_missing_column(tmp_path):
    f = tmp_path / "e.csv"
    f.write_text("date,category,amount\n2026-01-01,food,100\n")
    with pytest.raises(ParseError, match="description"):
        load_expenses(f)
