This repository is a FastAPI backend development kit for Codex.

Global rules:
- Use FastAPI only.
- Use uv as the only package manager.
- Do not use pip, poetry, or pip-tools.
- All API endpoints must be implemented using APIRouter.
- Business logic must live in the service layer.
- Schemas must use Pydantic v2 style.
- Do not modify database schema unless explicitly instructed.
- If requirements are ambiguous, stop and report instead of guessing.
