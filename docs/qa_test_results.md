# CloudQA - QA Test Results

## Test Environment

- GitHub Codespaces
- Python and Boto3
- Docker and DynamoDB Local
- Test date: December 18, 2026

## Functional Test Results

| Test ID | Description | Result |
|---|---|---|
| TC-001 | Database connectivity | PASS |
| TC-002 | Create database table | PASS |
| TC-003 | Create defect report | PASS |
| TC-004 | Retrieve existing defect | PASS |
| TC-005 | Retrieve nonexistent defect | PASS |
| TC-006 | Retrieve with empty ID | FAIL - Fixed and retested |
| TC-007 | List existing defects | PASS |
| TC-008 | Update defect status | PASS |
| TC-009 | Update nonexistent defect | PASS |
| TC-010 | Delete nonexistent defect | PASS |
| TC-011 | Delete existing defect | PASS |
| TC-012 | Verify deleted record is removed | PASS |

## Defect Report: BUG-001

- Title: Empty defect ID causes unhandled exception
- Requirements: FR-005 and FR-006
- Expected: User-friendly validation message
- Actual: DynamoDB ValidationException
- Root cause: Missing input validation before database request
- Resolution: Added input validation and exception handling
- Retest: PASS
- Regression tests: PASS
- Status: Resolved

## Usability Improvement

Added a List All Defects feature to allow users to locate
defect IDs without searching previous terminal output.

## Data Persistence Testing

Objective: Verify that defect records survive container removal and recreation.

### Test Procedure

1. Create the CloudQADefects table.
2. Create a test defect.
3. Verify the defect ID and record details.
4. Stop and remove the Docker container.
5. Recreate and start the container.
6. Verify the table and existing defect without recreating either.

### Results

| Validation | Result |
|---|---|
| Database connectivity | PASS |
| Table persistence | PASS |
| Defect count unchanged | PASS |
| Defect ID unchanged | PASS |
| Title, severity and status unchanged | PASS |

Overall Result: PASS

Persistent storage was implemented using a Docker bind mount and DynamoDB Local's database path configuration.

## Command-Line Interface Integration Testing

Objective: Verify that the interactive menu correctly integrates all CRUD operations and handles invalid user input.

| Test Scenario | Result |
|---|---|
| Launch application | PASS |
| Create defect | PASS |
| List defects | PASS |
| Retrieve existing defect | PASS |
| Update defect status | PASS |
| Preserve unchanged fields during update | PASS |
| Confirm defect deletion | PASS |
| Retrieve deleted defect | PASS |
| Reject invalid menu selection | PASS |
| Reject invalid severity | PASS |
| Preserve database integrity after invalid input | PASS |
| Return to menu after operations | PASS |
| Exit application gracefully | PASS |
| Deletion Cancellation Test | PASS |


Overall Result: PASS

The interactive CLI successfully integrates existing database
functions into a single application.

## REST API Functional Testing

Tools: FastAPI, Uvicorn, curl and DynamoDB Local

| Test Scenario | Observed Result | Status |
|---|---|---|
| API health check | 200 OK | PASS |
| List defects | 200 OK | PASS |
| Retrieve existing defect | 200 OK | PASS |
| Retrieve nonexistent defect | 404 Not Found | PASS |
| Create defect | New record created | PASS |
| Submit invalid severity | Validation error | PASS |
| Update defect status | 200 OK | PASS |
| Delete defect | 204 No Content | PASS |
| Retrieve deleted defect | 404 Not Found | PASS |
| Preserve existing database records | Original record unchanged | PASS |

Regression Testing: 14 of 14 existing automated tests passed.

Overall Result: PASS

## Automated API Testing

Tools: pytest, FastAPI TestClient and HTTPX2

| Test Scenario | Result |
|---|---|
| API health check | PASS |
| Complete CRUD lifecycle | PASS |
| Invalid severity | PASS |
| Missing title | PASS |
| Empty title | PASS |
| Missing description | PASS |
| Nonexistent defect operations | PASS |
| Invalid status update | PASS |

### Full Regression Suite

| Test Category | Passed | Total |
|---|---:|---:|
| Unit tests | 8 | 8 |
| Database integration tests | 6 | 6 |
| API tests | 8 | 8 |
| Total | 22 | 22 |

Overall Result: PASS

Shared pytest fixtures provide isolated test tables
and automated cleanup. API requests are tested
in-process using FastAPI TestClient.


## Continuous Integration Testing

- Test date: December 20, 2026
- Platform: GitHub Actions
- Runner: Ubuntu 24.04
- Python version: 3.14.2

| Workflow Run | Result | Details |
|---|---|---|
| Run #1 | FAIL | Python version unavailable on Ubuntu 26.04 runner |
| Run #2 | PASS | All 22 automated tests passed |

### CI Incident: CI-001

- Title: Python version incompatible with default CI runner
- Root cause: The requested Python build was unavailable for Ubuntu 26.04
- Resolution: Pinned the CI runner to Ubuntu 24.04
- Retest: PASS
- Regression tests: 22 of 22 passed
- Test execution time: 0.91 seconds
- Total successful workflow duration: 45 seconds
- Status: Resolved

## Remaining Work

- AWS cloud deployment
- Continuous delivery or deployment automation
- Continued expansion of test coverage
