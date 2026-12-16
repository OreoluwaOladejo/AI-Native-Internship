# Reviewer Checklist

Use this checklist to verify the Study Schedule Optimizer project.

## Installation
- [ ] Python 3.10 or later is installed.
- [ ] Virtual environment can be created and activated.
- [ ] Project installs successfully using `python -m pip install -e .`.
- [ ] Development dependencies install successfully.

## Functionality
- [ ] Application starts using `python src/main.py`.
- [ ] Subject and availability CSV files load successfully.
- [ ] Timetable generates successfully.
- [ ] Scheduling constraints are enforced.
- [ ] Generated timetable displays correctly.
- [ ] Timetable saves to `output/plan.csv`.

## Testing and Code Quality
- [ ] Automated tests pass using `python -m pytest`.
- [ ] Flake8 reports no errors using `python -m flake8 src tests`.
- [ ] Python modules and functions contain docstrings.

## Documentation and Packaging
- [ ] README.md contains setup and usage instructions.
- [ ] pyproject.toml contains project metadata and build configuration.
- [ ] requirements.txt lists development dependencies.
- [ ] LICENSE file is included.
- [ ] .gitignore excludes unnecessary files.

## Final Review
- [ ] Project runs successfully from a clean environment.
- [ ] Demo recording is available.
- [ ] Project is uploaded to GitHub.