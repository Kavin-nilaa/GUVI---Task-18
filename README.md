# PAT Task-18: Zen Portal automation

Python, Selenium, Behave (BDD), Page Object Model and Allure reports.

## Setup (macOS)
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
brew install allure        # Allure CLI, needed for the HTML report
cp .env.example .env       # then add your Zen Portal credentials
```
Google Chrome must be installed.

## Run
```bash
python run_tests.py
```
- JSON report: `reports/allure-results/`
- HTML report: `reports/allure-report/index.html`

## Scenarios
Successful login, unsuccessful login, input box validation, submit button, logout.

## Structure
- `features/` feature file, step definitions, hooks
- `pages/` page objects
- `utils/` configuration
