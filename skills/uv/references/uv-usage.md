# uv Usage Reference

## Add a dependency
uv add <package>

## Add a dev dependency
uv add --dev <package>

## Sync environment (lock + install)
uv sync

## Run commands
uv run pytest
uv run python -m app.main

## Notes
- Prefer pinning major versions when needed.
- Avoid introducing dependencies without explicit justification.
