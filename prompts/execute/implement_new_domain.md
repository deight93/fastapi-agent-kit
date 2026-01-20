Implement the domain exactly as the approved design.

Constraints:
- Allowed to modify only:
    - app/routers/**
    - app/services/**
    - app/schemas/**
    - app/dependencies/**
    - tests/**
- Do NOT change API contracts unless explicitly stated.
- Do NOT introduce new dependencies unless explicitly stated.

Steps:
1) Create router/service/schema/dependency files following skills/fastapi-core templates.
2) Register router (if required by existing structure).
3) Add tests for new endpoints (skills/testing).
4) Run tests using uv:
    - uv run pytest
5) Report:
    - files changed
    - commands executed
    - test results summary
