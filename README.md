# Playwright Professional Automation Framework

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Playwright](https://img.shields.io/badge/Playwright-1.64.1-green)
![Pytest](https://img.shields.io/badge/Pytest-9.2.0-orange)
![GitHub Actions](https://github.com/AbarnaSelv/Playwright_Professional_Framework/actions/workflows/pytest.yml/badge.svg)
![Automation](https://img.shields.io/badge/Automation-UI%20Testing-brightgreen)

A professional UI automation testing framework built using **Python, Playwright, and Pytest**, following the Page Object Model (POM) design pattern.

The framework automates key functionalities of the OrangeHRM demo application and integrates with GitHub Actions for continuous integration and automated test execution.

## Project Overview

This project demonstrates a scalable and maintainable approach to UI test automation, including reusable page classes, centralized test data, logging, failure screenshots, HTML reporting, and CI integration.

**Application Under Test:** [OrangeHRM Open Source Demo](https://opensource-demo.orangehrmlive.com/)

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution and test management |
| Page Object Model | Framework design pattern |
| JSON | External test data management |
| Python Logging | Execution logs |
| pytest-html | HTML test reports |
| Git & GitHub | Version control |
| GitHub Actions | Continuous Integration |

## Framework Architecture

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
├── .github/
│   └── workflows/
│       └── pytest.yml
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── .gitignore
```

## Automated Test Scenarios

### Login Module
- Verify successful login with valid credentials.
- Verify unsuccessful login with invalid credentials.
- Execute multiple invalid login scenarios using Pytest parameterization.

### Admin Module
- Verify user selection and checkbox behaviour.
- Verify user role selection.
- Verify user status selection.

### Personal Details Module
- Navigate to Personal Details.
- Update gender.
- Select date of birth.
- Save and verify updated information.

### PIM Module
- Search employees using Employee ID.
- Verify employee search results.
- Reset employee search.
- Add a new employee.
- Verify the newly created employee using Employee ID.

## Framework Features

- **Page Object Model:** Separates page locators and application interactions from test cases.
- **Reusable Fixtures:** Provides browser and authenticated-page fixtures through `conftest.py`.
- **Data-Driven Testing:** Uses external JSON test data and Pytest parameterization.
- **Logging:** Maintains execution logs for debugging and traceability.
- **Failure Screenshots:** Automatically captures screenshots when test execution fails.
- **HTML Reporting:** Generates detailed execution reports using pytest-html.
- **CI Integration:** Executes the automation suite through GitHub Actions.
- **Headless Execution:** Runs the browser in headless mode in the CI environment and headed mode locally.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AbarnaSelv/Playwright_Professional_Framework.git
cd Playwright_Professional_Framework
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Git Bash:

```bash
source venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Playwright browser

```bash
playwright install chromium
```

## Test Execution

Run the complete test suite:

```bash
python -m pytest
```

Run tests by module:

```bash
python -m pytest -m login
python -m pytest -m admin
python -m pytest -m personal_details
python -m pytest -m pim
```

## Test Reports

After execution, the HTML report is generated at:

```text
reports/report.html
```

Open the report in a browser to review test execution results.

Failure screenshots are saved in:

```text
screenshots/
```

Execution logs are maintained in:

```text
logs/automation.log
```

## Continuous Integration – GitHub Actions

This project uses GitHub Actions to automate test execution.

The workflow is triggered by:
- Pushes to the `main` branch.
- Pull requests targeting the `main` branch.
- Manual workflow execution.

The CI workflow:
1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Installs Playwright Chromium.
5. Executes the Pytest suite.
6. Uploads HTML reports and failure screenshots as workflow artifacts.

**Latest CI execution:** Successfully completed.

## Repository

[Playwright Professional Automation Framework – GitHub](https://github.com/AbarnaSelv/Playwright_Professional_Framework)

## Author

**Abarna S.**

QA Automation Engineer | Python | Playwright | Pytest | Selenium | Java

[GitHub Profile](https://github.com/AbarnaSelv)