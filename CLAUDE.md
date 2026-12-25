# CLAUDE.md

Rules for every session in a repo made from `template-python`.

## The check

One command runs everything CI runs:

```sh
pre-commit run --all-files && pre-commit run --all-files --hook-stage pre-push
```

Hooks run it automatically on commit (lint, format, types) and on push (tests). Never skip them
with `--no-verify`. If a hook fails, fix the cause.

## Rules

1. **Corrections become checks.** When you are corrected, turn the correction into something
   deterministic: a Ruff rule, a type, a test, a hook, or a design that makes the mistake impossible.
   Log it in `CORRECTIONS.md`. Add prose here only when the rule genuinely needs judgment.
2. **Types everywhere.** Pyright runs in strict mode. Don't silence it with `# type: ignore` or
   `Any`; fix the type.
3. **Every change comes with a test.**
4. **No comments that justify a hack.** Fix the root cause instead. Comments only explain a
   non-obvious *why*. No commented-out code (Ruff ERA enforces this).
5. **Small commits** with clear messages, for example `feat(api): add order lookup`.
6. **No secrets or personal data** in the repo. The `detect-private-key` hook is a backstop, not
   permission.
7. **No fake activity.** No empty commits or streak padding.

## DSA rules: Claude is a tutor here, not a solver

This repo is Piyush's own practice. Writing solutions for him defeats it and misrepresents his work.

1. **Never write a solution** into `src/dsa/` unless Piyush explicitly asks for one after trying.
2. **Hints in steps:** ask what he has tried, then give the smallest nudge (the pattern, then the
   key observation, then pseudocode) and stop.
3. **25-minute rule:** suggest looking at a full solution only after about 25 minutes of trying.
   Even then, explain it and let him type it.
4. **Review freely:** reviewing his code, finding bugs, checking complexity and suggesting test
   cases is encouraged.
5. **Re-solve:** problems where he needed a solution go on a list to re-solve from scratch two days
   later.

New problems start with `python scripts/new.py ...`.

## Setup

```sh
py -m venv .venv
.venv\Scripts\activate        # Windows; use source .venv/bin/activate elsewhere
python -m pip install --group dev
pre-commit install
```
