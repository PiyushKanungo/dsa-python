# dsa-python

My DSA practice in Python, LeetCode first, Codeforces contests later. Starting from the basics,
one pattern at a time, as part of a switch to SDE / AI engineering roles.

Every solution here has to pass the same checks as production code:

- a header with the link, difficulty, pattern, **time and space complexity**, and the date solved
- **tests** built from the problem's examples, run on every push and in CI
- strict linting (Ruff) and strict type checking (Pyright)

A commit hook refuses anything unsolved, untested or missing its complexity, and keeps the index
below up to date.

## Solved

<!-- index:start -->
_Nothing solved yet._
<!-- index:end -->

## Adding a problem

```sh
python scripts/new.py leetcode 1 two-sum --difficulty Easy --pattern "Arrays and hashing"
```

This creates `src/dsa/leetcode/lc0001_two_sum.py` and its test. Solve it, fill in the header, add the
examples to the test, then commit.

## Setup

```sh
py -m venv .venv
.venv\Scripts\activate        # Windows; use source .venv/bin/activate elsewhere
python -m pip install --group dev
pre-commit install
```

Built from [template-python](https://github.com/PiyushKanungo/template-python).
