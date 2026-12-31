# SauceDemo login checks

Small Python, Playwright, pytest project using Page Object Model. It covers exactly two login cases: successful `standard_user` login and invalid credentials.

## Setup and run

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m playwright install chromium
HEADLESS=1 .venv/bin/python -m pytest
```

Set `HEADLESS=0` to run with a visible browser when a display is available. Tests create raw Allure results in `allure-results/`. Install the Allure CLI, then run `allure generate allure-results --clean -o allure-report` to create the HTML report. No pytest HTML report is used.

`config.py` contains URL, browser, and credential configuration. `pages/login_page.py` holds reusable page locators and login actions. `tests/test_login.py` contains the two assertions. `conftest.py` manages the browser fixture and captures screenshots on failures. `pytest.ini` configures pytest and Allure results. `Jenkinsfile` sets up Python/Chromium, runs headless tests, and publishes results with the Jenkins Allure plugin. `requirements.txt` lists Python packages; `.gitignore` excludes local and generated files.
