# CloudQA - Application Requirements

## Project Objective

Develop a defect tracking application using Python and AWS services to demonstrate software development, cloud computing, and quality assurance skills.

## Functional Requirements

| ID | Requirement |
|---|---|
| FR-001 | Create a new defect report |
| FR-002 | Retrieve existing defect reports |
| FR-003 | Update a defect report |
| FR-004 | Delete a defect report |
| FR-005 | Validate required input fields |
| FR-006 | Handle invalid requests gracefully |

## Defect Report Fields

- Defect ID
- Title
- Description
- Severity (Low, Medium, High, Critical)
- Status (Open, In Progress, Resolved)
- Created date
- Updated date

## User Stories

- As a QA tester, I want to create defect reports so that I can document software issues.
- As a QA tester, I want to retrieve and update existing defects so that I can track their progress.
- As a QA tester, I want to delete unnecessary defect reports.

## Acceptance Criteria

- Each defect receives a unique identifier.
- Title and description are required.
- New defects default to Open status.
- Invalid severity and status values are rejected.
- Saved defect reports can be retrieved.
- Updates are saved correctly.
- Deleted defects can no longer be retrieved.

## Development Environment

- Python
- GitHub Codespaces
- Docker
- DynamoDB Local

## Planned AWS Services

- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- AWS IAM
- Amazon CloudWatch

## Testing Strategy

- Functional testing
- Input validation
- Positive and negative test cases
- Regression testing
- Sanity testing
- API testing
- Automated testing
