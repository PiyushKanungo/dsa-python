# Corrections → checks

Every time the AI (or a reviewer) corrects something, add a row. The "Check" column should name a
real, automatic check, not a sentence in CLAUDE.md.

| Date | Correction | Check that now enforces it |
|---|---|---|
| 24 Dec 2026 | Formatting failures only caught in CI, after pushing | `ruff format` hook on commit; CI runs the same hooks |
