# CloudQA

[![CloudQA CI](https://github.com/JessicaDaisDev/CloudQA/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/JessicaDaisDev/CloudQA/actions/workflows/ci.yml)

CloudQA is a Python-based defect tracking application designed to demonstrate software quality assurance, REST API development, database integration, automated testing, and continuous integration.

The project currently uses DynamoDB Local in a Docker container. AWS cloud deployment is planned as a future enhancement.

## Features

- Create, retrieve, list, update, and delete defect reports
- Interactive command-line interface (CLI)
- REST API built with FastAPI
- Input validation and exception handling
- Persistent local database storage
- Automated unit, database integration, and API tests
- Continuous integration with GitHub Actions

## Technologies

| Technology | Purpose |
|---|---|
| Python 3.14 | Application development |
| FastAPI | REST API framework |
| Pydantic | Request validation |
| Uvicorn | ASGI web server |
| Amazon DynamoDB Local | NoSQL database |
| Boto3 | Database communication |
| Docker Compose | Local container management |
| pytest | Automated testing |
| FastAPI TestClient | API testing |
| GitHub Actions | Continuous integration |
| GitHub Codespaces | Development environment |

## Architecture

```mermaid
flowchart TD
    A[Command-Line Interface] --> C[Python CRUD Functions]
    B[FastAPI REST API] --> C
    C --> D[Boto3 SDK]
    D --> E[DynamoDB Local]
    F[Automated Tests] --> B
    F --> C
    G[GitHub Actions] --> F
```

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | API health check |
| GET | /defects | List all defects |
| GET | /defects/{defect_id} | Retrieve a defect |
| POST | /defects | Create a defect |
| PATCH | /defects/{defect_id} | Update defect status |
| DELETE | /defects/{defect_id} | Delete a defect |

## Getting Started

### Prerequisites

- Python 3.14
- Docker with Docker Compose
- Git

### Installation (Linux or GitHub Codespaces)

```bash
git clone https://github.com/JessicaDaisDev/CloudQA.git
cd CloudQA
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
mkdir -p .local/dynamodb
docker compose up -d
```

Once DynamoDB Local has started, verify connectivity and create the application table:

```bash
python check_connection.py
python create_table.py
```

### Run the CLI

```bash
python app.py
```

### Run the REST API

```bash
python -m uvicorn api:app --host 127.0.0.1 --port 8001
```

Interactive API documentation:

- Swagger UI: http://127.0.0.1:8001/docs
- ReDoc: http://127.0.0.1:8001/redoc

### Run Automated Tests

With DynamoDB Local running:

```bash
python -m pytest -v
```

## Quality Assurance

| Test Category | Passed | Total |
|---|---:|---:|
| Unit testing | 8 | 8 |
| Database integration testing | 6 | 6 |
| REST API testing | 8 | 8 |
| **Total** | **22** | **22** |

The automated test suite covers positive and negative scenarios, CRUD operations, input validation, error handling, and database integrity.

Shared pytest fixtures create isolated test tables and perform automatic cleanup.

## Continuous Integration

GitHub Actions automatically executes the regression test suite when changes are pushed to the main branch or submitted through a pull request targeting main.

The pipeline configures Python, installs dependencies, starts an isolated in-memory DynamoDB Local database, verifies connectivity, runs automated tests, and cleans up the test environment.

## Documentation

- [Project Requirements](docs/requirements.md)
- [QA Test Results and Defect Reports](docs/qa_test_results.md)

## Project Status

- [x] Python application development
- [x] Database integration
- [x] Command-line interface
- [x] REST API implementation
- [x] Manual and automated testing
- [x] Continuous integration
- [ ] AWS cloud deployment

## Author

Jessica Dais

[GitHub Profile](https://github.com/JessicaDaisDev)
