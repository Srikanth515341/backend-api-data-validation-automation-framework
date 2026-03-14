# Backend API & Data Validation Automation Framework

A professional backend-focused test automation framework designed to validate **REST APIs, backend business logic, data integrity, and service reliability** in modern distributed systems.

This project demonstrates real-world QA automation practices used in **API-driven platforms, fintech systems, SaaS platforms, and microservices architectures**.
The framework combines **API validation, contract testing, data-driven testing, service mocking, database validation, UI smoke checks, performance testing samples, containerized execution, and CI/CD integration**.

---

# Project Objective

In modern distributed systems, backend services handle the core business logic and data processing of applications.
Quality Assurance Engineers must ensure APIs:

* behave correctly across multiple operations
* return valid and consistent responses
* maintain database integrity
* remain stable across deployments
* perform reliably under load
* integrate properly with dependent services

This project implements a **scalable backend automation framework** that validates API functionality, backend data consistency, and service reliability using Python and modern QA automation tools.

---

# Technology Stack

Python 3.13
pytest
Requests
pytest-xdist (parallel execution)
Allure Reporting
PostgreSQL (database validation)
Behave (BDD / Gherkin)
Selenium (UI smoke validation)
responses (API mocking / stubbing)
JSON Schema validation
CSV / YAML data-driven testing
Docker (containerized execution)
Jenkins (CI/CD pipeline integration)
JMeter (sample performance testing)

---

# Framework Architecture

```
backend-api-data-validation-automation-framework

framework
│
├── api
│   ├── api_client.py
│   └── api_endpoints.py
│
├── core
│   ├── config_loader.py
│   ├── logger.py
│   └── retry_handler.py
│
├── database
│   └── db_client.py
│
├── validation
│   ├── schema_validator.py
│   └── response_validator.py
│
├── utils
│   ├── data_loader.py
│   └── helpers.py

tests
│
├── api
│   ├── test_books_api.py
│   ├── test_authors_api.py
│   ├── test_users_api.py
│   ├── test_contract_api.py
│   ├── test_mocked_books_api.py
│   └── test_data_driven_api.py
│
├── database
│   └── test_books_db_validation.py
│
├── smoke
│   └── test_smoke_api.py
│
├── ui
│   └── test_ui_smoke.py

features
│
├── books.feature
└── steps
    └── books_steps.py

test_data
│
├── books_payloads.json
├── books_payloads.csv
└── books_payloads.yaml

schemas
config
reports
logs
docker
performance

requirements.txt
pytest.ini
behave.ini
Jenkinsfile
README.md
```

---

# Test Coverage

The automation suite validates the following API modules:

Books API
Authors API
Users API

Each module includes validation for:

* GET requests
* POST requests
* PUT requests
* DELETE requests
* negative scenarios
* invalid ID handling

---

# Validation Layers Implemented

The framework includes multiple validation layers used in real QA environments:

API response validation
JSON schema validation (contract testing)
Database query validation
Service mocking and API stubbing
BDD scenarios using Gherkin
Data-driven API validation
UI smoke validation
Regression and smoke test tagging

---

# BDD Support (Behave / Gherkin)

The framework supports Behavior-Driven Development using **Behave and Gherkin syntax**.

Example scenario:

```
Feature: Books API validation

Scenario: Fetch all books successfully
Given the Books API endpoint is available
When I send a GET request to fetch all books
Then the response status code should be 200
And the response should contain a non-empty list of books
```

Run BDD tests:

```
behave
```

---

# Service Mocking and API Stubbing

The framework simulates external service behavior using the **responses** library.

This enables testing of:

* successful mocked responses
* service unavailable scenarios
* invalid request responses
* timeout simulations

This approach allows backend logic validation when dependent services are unavailable.

---

# Contract Testing

The framework validates API responses against **JSON schema contracts**.

Contract files are stored in the `schemas/` directory.

Example validation:

* Books API contract
* Authors API contract
* Users API contract

Contract testing ensures API responses remain consistent across deployments.

---

# Data-Driven Testing

The framework supports structured test data execution using:

JSON datasets
CSV datasets
YAML datasets

Example data-driven execution:

```
pytest tests/api/test_data_driven_api.py
```

This allows large-scale test execution using multiple payload variations.

---

# UI Smoke Validation

Lightweight UI smoke tests are implemented using **Selenium** to verify basic frontend availability.

Example validations:

* Swagger documentation page loads
* API documentation version visible
* endpoint documentation present

Run UI smoke tests:

```
pytest tests/ui/test_ui_smoke.py
```

---

# Parallel Execution

The framework supports parallel test execution using **pytest-xdist**.

Example:

```
pytest -n 4
```

Parallel execution significantly reduces execution time for large test suites.

---

# Allure Reporting

Allure provides interactive test execution reports.

Run tests with Allure:

```
pytest --alluredir=reports/allure-results --clean-alluredir
```

Generate report:

```
allure serve reports/allure-results
```

The report includes:

* test execution timeline
* pass/fail statistics
* test steps
* failure details
* execution history

---

# Database Validation

The framework validates backend data using PostgreSQL.

Example validations:

* database connection verification
* query execution validation
* backend data integrity checks

Database validation ensures API operations correctly affect backend data.

---

# Docker Execution

The framework supports containerized test execution.

Build Docker image:

```
docker build -f docker/Dockerfile -t backend-api-framework .
```

Run tests inside container:

```
docker run --rm backend-api-framework
```

Database tests are skipped in container environments when local PostgreSQL instances are not accessible.

---

# Jenkins CI/CD Integration

The project includes a Jenkins pipeline that simulates enterprise CI/CD automation.

Pipeline stages include:

* checkout source code
* install dependencies
* execute automated tests
* generate reports

---

# Performance Testing (JMeter)

A sample JMeter performance test plan is included in:

```
performance/api_performance_test.jmx
```

This test simulates concurrent users sending requests to the Books API endpoint and validates response performance.

---

# Demo API Used

Public API used for automation testing:

[https://fakerestapi.azurewebsites.net/index.html](https://fakerestapi.azurewebsites.net/index.html)

This API provides endpoints for books, authors, and users which are suitable for demonstrating API automation.

---

# How to Run the Project Locally

Create virtual environment

```
python -m venv venv
```

Activate environment

Windows:

```
venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

Run all tests

```
pytest
```

Run BDD tests

```
behave
```

---

# Project Highlights

Professional QA framework architecture
Reusable API client layer
Centralized configuration management
Schema and contract validation
Database integrity verification
Data-driven testing support
Service mocking and stubbing
BDD testing with Gherkin
UI smoke validation with Selenium
Parallel execution support
Containerized test execution
CI/CD pipeline integration
Interactive reporting with Allure

---

# Author

Srikanth Nelluri
Software Quality Assurance Engineer
Master's in Software Engineering – EPITA

---

If you want, I can also show you **one more improvement recruiters love**:
how to add **GitHub badges (build status, test count, Python version, etc.)** to make this README look like a **real senior QA automation repository**.
