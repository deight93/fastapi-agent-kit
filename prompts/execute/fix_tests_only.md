Fix failing tests with minimal changes.

Rules:
- Do NOT refactor unrelated code.
- Do NOT rename/move files.
- Keep changes minimal and localized.

Steps:
1) Identify failing tests and root cause.
2) Apply the smallest fix.
3) Re-run:
    - uv run pytest
4) Report the fix and why it is correct.
