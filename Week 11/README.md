# Week 11 – Expense Tracker

## Project Overview

This project is an improved version of my Week 6 Expense Tracker, completed as part of the FIP AI-Native Python Internship.

The application allows users to record and manage their daily expenses using Python and CSV file storage.

During Week 11, I focused on improving code quality through refactoring, automated testing, logging, debugging and documentation.

## Features

- Add new expenses.
- View recorded expenses.
- View spending summaries by category.
- Calculate total spending.
- Validate expense amounts.
- Store expenses in a CSV file.
- Record application activities and errors using logging.

## Technologies Used

- Python
- Pytest
- CSV
- Logging
- VS Code



## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project folder:

```bash
cd "Week 11"
```

3. Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Run the following command:

```bash
python main.py
```

The application displays a menu that allows users to add expenses, view expenses, view category summaries, calculate total spending and exit.

## Running the Tests

This project uses pytest for automated testing.

Run all tests using:

```bash
python -m pytest tests/ -v
```

## Test Summary

The project contains eight automated tests.

| Test | Description |
|---|---|
| 1 | Calculates the total of multiple expenses |
| 2 | Calculates spending totals by category |
| 3 | Formats an expense correctly |
| 4 | Calculates the total of an empty expense list |
| 5 | Calculates the total of a single expense |
| 6 | Rejects a zero expense amount |
| 7 | Rejects a negative expense amount |
| 8 | Handles a missing expense CSV file |

**Final result:** 8 tests passed.

## Logging

Logging was implemented to record important application activities in `app.log`.

The application records:

- INFO: Successful expense additions and file loading activities.
- WARNING: Invalid expense input.
- ERROR: File handling failures.

## Debugging and Bug Fixes

Two intentional bugs were introduced, identified through automated testing and investigated using the VS Code debugger.

### Bug 1: Incorrect Total Calculation

The total calculation function replaced the previous value instead of accumulating expense amounts.

**Fix:** Changed the assignment to `total += expense["amount"]`.

### Bug 2: Zero Amount Accepted

The amount validation function accepted zero as a valid expense amount.

**Fix:** Changed the validation condition to `amount <= 0`.

More details and debugging screenshots are available in `BUG_LOG.md`.

## Demonstration Video

Demo video: https://drive.google.com/file/d/15y_64WwilpnckoW6q_98jo_Sgb_0rvkq/view?usp=sharing