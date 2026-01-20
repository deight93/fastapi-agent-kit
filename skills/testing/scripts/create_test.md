## create_test

Purpose:
Create a test file scaffold for a given domain component.

Inputs:
- target_type: one of ["router", "service"]
- domain_name

Behavior:
- Create tests/routers/test_{domain}_router.py for router tests
- Create tests/services/test_{domain}_service.py for service tests
- Use Arrange-Act-Assert structure
- Use dependency overrides pattern for router tests

Constraints:
- Do not introduce new dependencies without uv
