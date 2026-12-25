# template-python

A Python project template where the rules are enforced by tools, not by memory.

- **Ruff** for linting and formatting, with a strict rule set (including no commented-out code and
  no stray `print()`)
- **Pyright** in strict mode
- **pytest**
- **pre-commit hooks**: lint, format and type checks on every commit; tests on every push
- **CI** that runs exactly the same hooks, so a green local run means a green CI run
- **`CLAUDE.md`** with working rules for AI coding agents, and **`CORRECTIONS.md`**, a log of
  corrections turned into automatic checks

## Use it

```sh
gh repo create my-project --template PiyushKanungo/template-python --public --clone
cd my-project
py -m venv .venv
.venv\Scripts\activate        # Windows; use source .venv/bin/activate elsewhere
python -m pip install --group dev
pre-commit install
```

Then rename `src/example` and the `name` in `pyproject.toml`, and delete the example code.

## Run every check

```sh
pre-commit run --all-files && pre-commit run --all-files --hook-stage pre-push
```

## Why

AI agents copy whatever patterns a codebase already has. Every correction that only lives in a
prompt gets forgotten; every correction that becomes a lint rule, a type or a test is enforced
forever. This template starts every project that way.
