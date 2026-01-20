## add_dependency

Purpose:
Add a dependency using uv.

Inputs:
- package
- dev: boolean (optional)

Command:
- uv add <package>
- uv add --dev <package>  (if dev=true)

Behavior:
- Update lock files as uv does
- Do not use any other package manager
