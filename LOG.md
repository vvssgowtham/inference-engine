## Day 1 · Tue 1 Dec
- did: repo + uv (Rust package manager, like npm) + ruff (linter/formatter, like ESLint + Prettier) + pytest; first test passes
- broke: pytest had to go inside a virtual env, not a global install. venv = per-project box for Python + packages (like node_modules)
- next: type hints + dataclasses vs Java records

## Day 2 · Wed 2 Dec
- did: type hints (checked by mypy before running, ignored at runtime) + dataclasses; frozen=True ≈ Java record; field(default_factory=list) stops shared lists
- broke: first time writing Python tests, took most of the hour. 11 pass, 100% coverage on schemas.py
- next: asyncio vs Node's event loop