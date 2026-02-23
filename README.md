# Fintech Loans QA Portfolio

This repository contains a QA-focused portfolio project for a demo fintech loans API.

## Project Scope

- API under test: `app/main.py` (FastAPI)
- Automated API tests: `qa/api_tests`
- Smoke and regression segregation via pytest markers
- CI workflows:
  - PR smoke checks: `.github/workflows/pr-smoke.yml`
  - Nightly regression: `.github/workflows/nightly-regression.yml`
- Basic load testing example: `load_tests/k6/smoke.js`

## Tech Stack

- Python 3
- FastAPI + Uvicorn
- Pytest
- Requests
- Pydantic
- Allure reporting

## API Test Structure

`qa/api_tests` includes:

- `clients/`: API client wrappers (`auth`, `loans`, base HTTP client)
- `schemas/`: response contract models
- `tests/`: smoke, regression, and negative scenarios
- `conftest.py`: fixtures and local API bootstrap for test execution

## Test Commands

From repository root:

```bash
.venv/bin/python -m pytest qa/api_tests
```

Smoke only:

```bash
.venv/bin/python -m pytest qa/api_tests -m smoke
```

Regression only:

```bash
.venv/bin/python -m pytest qa/api_tests -m regression
```

Negative tests only:

```bash
.venv/bin/python -m pytest qa/api_tests/tests/test_negative_regression.py
```

## Allure Reports

Generate results:

```bash
.venv/bin/python -m pytest qa/api_tests --alluredir=allure-results
```

Serve report:

```bash
allure serve allure-results
```

## Notes

- The test setup can auto-start the local API when `BASE_URL` is not set.
- By default, tests use `http://127.0.0.1:18080` unless overridden by environment variable.
