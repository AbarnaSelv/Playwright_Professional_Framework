# Playwright Professional Automation Framework

A professional UI test automation framework built using **Python, Playwright, and Pytest**, following the Page Object Model (POM) design pattern.

The framework automates key workflows of the [OrangeHRM Demo Application](https://opensource-demo.orangehrmlive.com/), including login, Admin, Personal Details, and PIM functionality.

## Tech Stack

- **Language:** Python
- **Automation Tool:** Playwright
- **Test Framework:** Pytest
- **Design Pattern:** Page Object Model (POM)
- **Test Data:** JSON
- **Logging:** Python Logging
- **Reporting:** Pytest HTML
- **Version Control:** Git and GitHub

## Framework Features

- Page Object Model for maintainable and reusable code.
- Reusable browser and authenticated-page fixtures.
- Valid and invalid login scenario testing.
- Parameterized test execution using external JSON test data.
- Admin module testing, including role, status, and checkbox behaviour.
- Personal Details testing, including gender and date-of-birth selection.
- PIM employee search, employee creation, and Employee ID verification.
- Centralized logging to file and console.
- Automatic screenshots on test failures.
- HTML test execution reports.
- Pytest markers for module-wise test execution.

## Project Structure

```text
Playwright_Professional_Framework/
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── dashboard_page.py
│   ├── personal_details_page.py
│   ├── admin_page.py
│   └── pim_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_admin.py
│   ├── test_personal_details.py
│   └── test_pim.py
│
├── test_data/
│   └── test_data.json
│
├── utils/
│   ├── config.py
│   ├── logger.py
│   └── test_data_reader.py
│
├── logs/
├── screenshots/
├── reports/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── .gitignore
```

## Prerequisites

Install the following before running the framework:

- Python 3.10 or later
- Git
- Visual Studio Code (recommended)

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the project directory

```bash
cd Playwright_Professional_Framework
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Playwright browsers

```bash
playwright install chromium
```

## Running Tests

### Run the complete test suite

```bash
pytest
```

### Run login tests

```bash
pytest -m login
```

### Run Admin tests

```bash
pytest -m admin
```

### Run Personal Details tests

```bash
pytest -m personal_details
```

### Run PIM tests

```bash
pytest -m pim
```

## Test Data Management

Test data is maintained separately in:

```text
test_data/test_data.json
```

The framework reads test data using the reusable `load_test_data()` utility.

Parameterized login tests use multiple credential combinations from the JSON file, making it easier to add scenarios without duplicating test functions.

## Logging

The framework uses Python's built-in logging module.

Logs are written to:

```text
logs/automation.log
```

Execution logs are also displayed in the terminal.

## Screenshots on Test Failure

The framework captures a screenshot automatically when a test's execution phase fails.

Screenshots are saved in:

```text
screenshots/
```

## HTML Test Reports

The framework uses `pytest-html` to generate an execution report.

After running the test suite, open:

```text
reports/report.html
```

The report provides test execution details and results.

## Future Enhancements

- GitHub Actions CI/CD integration.
- Additional UI and API automation scenarios.
- Cross-browser execution.
- Enhanced reporting and test coverage.

## Author

**Abarna S.**

QA Automation Engineer | Python | Playwright | Pytest | Selenium | Java

GitHub: [https://github.com/AbarnaSelv](https://github.com/AbarnaSelv)
