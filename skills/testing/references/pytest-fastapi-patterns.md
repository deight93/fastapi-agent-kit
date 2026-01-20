# Pytest + FastAPI Patterns

## Recommended layout

tests/
conftest.py
test_health.py
routers/
test_device_router.py
services/
test_device_service.py

## Core patterns

### 1) TestClient vs AsyncClient
- If your app is async, you can still use fastapi.testclient.TestClient for many cases.
- For full async stack, prefer httpx.AsyncClient.

### 2) Dependency overrides
Use `app.dependency_overrides` to replace:
- DB sessions
- auth context
- external APIs

Example (conceptual):

- override `get_current_user` to return a fixed user
- override `get_db` to return a fake session

### 3) Arrange-Act-Assert
Keep each test structured:
- Arrange: dependencies + inputs
- Act: call endpoint
- Assert: response and side-effects

### 4) Don't test FastAPI itself
Focus on:
- status codes
- payload shape
- business rules
- error mapping

### 5) Error mapping
Service raises domain exceptions
Router converts to HTTPException with correct status code
Test both happy + error paths
