"""Data model for one expense row."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class Expense:
    """A single expense entry."""

    day: date
    category: str
    description: str
    amount: Decimal

    @property
    def month(self) -> str:
        """Return the month as YYYY-MM, handy for grouping."""
        return self.day.strftime("%Y-%m")
