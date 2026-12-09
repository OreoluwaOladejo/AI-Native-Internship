import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import main as expense_tracker
from main import (
    calculate_total,
    calculate_category_totals,
    validate_amount,
    format_expense,
    load_expenses
)


# TEST 1: Check total spending for multiple expenses
def test_calculate_total():

    expenses = [
        {"amount": 2000},
        {"amount": 3000},
        {"amount": 1500}
    ]

    result = calculate_total(expenses)

    assert result == 6500


# TEST 2: Check category totals and capitalization
def test_calculate_category_totals():

    expenses = [
        {"category": "Food", "amount": 2000},
        {"category": "food", "amount": 3000},
        {"category": "Transport", "amount": 1500}
    ]

    result = calculate_category_totals(expenses)

    assert result == {
        "Food": 5000,
        "Transport": 1500
    }


# TEST 3: Check expense formatting
def test_format_expense():

    expense = {
        "date": "2026-12-09",
        "category": "Food",
        "description": "Lunch",
        "amount": 2500
    }

    result = format_expense(expense)

    assert "2026-12-09" in result
    assert "Food" in result
    assert "Lunch" in result
    assert "2,500.00" in result


# TEST 4: Check total for an empty expense list
def test_calculate_total_empty_list():

    expenses = []

    result = calculate_total(expenses)

    assert result == 0


# TEST 5: Check total for a single expense
def test_calculate_total_single_expense():

    expenses = [
        {"amount": 4500}
    ]

    result = calculate_total(expenses)

    assert result == 4500


# TEST 6: Check that zero amounts are rejected
def test_validate_amount_zero():

    try:
        validate_amount("0")
        assert False

    except ValueError:
        assert True


# TEST 7: Check that negative amounts are rejected
def test_validate_amount_negative():

    try:
        validate_amount("-500")
        assert False

    except ValueError:
        assert True


# TEST 8: Check that a missing expense file is handled
def test_load_expenses_missing_file(tmp_path, monkeypatch):

    file_path = tmp_path / "expenses.csv"

    monkeypatch.setattr(expense_tracker, "FILE_PATH", file_path)

    result = load_expenses()

    assert result == []
    assert file_path.exists()
    assert file_path.read_text().strip() == "date,category,description,amount"
