# testing skill set

This skill set standardizes testing for FastAPI applications.

## Goals
- Provide consistent pytest structure
- Ensure router/service layers are testable
- Encourage dependency overrides for isolation

## Principles
- Tests should not require real external systems unless explicitly requested.
- Prefer dependency overrides + in-memory fakes.
- Keep tests deterministic and fast.

## Covered
- Test scaffolding (pytest.ini, conftest)
- Endpoint tests
- Service unit tests
- Auth tests (optional)
