# Study Schedule Optimizer

A Python application that generates study timetables based on subject difficulty, weekly study hours, exam dates, priorities, and available study time.

## Features

- Loads subject information and availability from CSV files.
- Calculates subject priorities.
- Generates study schedules based on availability.
- Detects scheduling conflicts.
- Enforces daily study limits and break rules.
- Reports unscheduled study hours.
- Saves generated timetables as CSV files.

## Project Structure

```text
study-schedule-optimizer/
├── data/
│   ├── availability.csv
│   └── subjects.csv
├── output/
│   └── plan.csv
├── Screenshots/
├── src/
│   ├── main.py
│   └── scheduler.py
├── tests/
│   └── test_scheduler.py
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml
└── requirements.txt
```

## Requirements

- Python 3.10 or later
- pip

## Installation

Clone the repository:

```bash
git clone https://github.com/OreoluwaOladejo/study-schedule-optimizer.git
cd study-schedule-optimizer
```

Create and activate a virtual environment.

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the project:

```bash
python -m pip install -e .
```

Install development dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python src/main.py
```

Follow the menu instructions to load study data, generate a timetable, view your schedule, and save the results.

## Running Tests

```bash
python -m pytest
```

The project includes 7 automated tests covering scheduling constraints and error handling.

## Code Quality

Check the project using Flake8:

```bash
python -m flake8 src tests
```

## Input Data

- `data/subjects.csv`: Contains subject names, difficulty levels, weekly study hours, exam dates, and priorities.
- `data/availability.csv`: Contains available study periods.

## Output

Generated study schedules are saved in:

```text
output/plan.csv
```

## Technologies Used

- Python
- CSV
- Pytest
- Flake8
- Setuptools

## Licence

This project is licensed under the MIT Licence. See the `LICENSE` file for details.

## Troubleshooting

- **`python` is not recognised:** reinstall Python and tick "Add python.exe to PATH", then reopen the terminal.
- **PowerShell blocks activation ("running scripts is disabled"):** run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again.
- **`ModuleNotFoundError`:** make sure the virtual environment is active (you should see `(.venv)` in the prompt) and that you run commands from the project root.
- **"Subjects file was not found":** run the program from the project root so that `data/subjects.csv` can be found.
- **`pytest` or `flake8` not found:** run `python -m pip install -r requirements.txt`.

## Reviewer Checklist

See [REVIEWER_CHECKLIST.md](REVIEWER_CHECKLIST.md).

## Demo

[Watch the demo video](https://drive.google.com/file/d/1dqgf7Ax197pByxg8VozmVNdQsWLUv9dL/view?usp=sharing)

