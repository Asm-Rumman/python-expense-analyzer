from pathlib import Path

from expense_analyzer.cli import main

SAMPLE = Path(__file__).resolve().parent.parent / "data" / "sample_expenses.csv"


def test_cli_prints_report(capsys):
    assert main([str(SAMPLE), "--budget", "food=5000"]) == 0
    out = capsys.readouterr().out
    assert "Expenses: 10" in out
    assert "By category" in out
    assert "food" in out and "over by" in out


def test_cli_missing_file(capsys):
    assert main(["nope.csv"]) == 1
    assert "error:" in capsys.readouterr().err
