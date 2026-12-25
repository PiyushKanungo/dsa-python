"""Check every solution and rebuild the README index.

Each solution must have a filled-in header (link, difficulty, pattern, time, space, date solved),
must actually be solved, and must have a test file with real tests.

    python scripts/check_solutions.py          # check, and update the README index
    python scripts/check_solutions.py --check  # check only; fail if the index is stale
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "dsa"
TESTS = ROOT / "tests"
README = ROOT / "README.md"
START = "<!-- index:start -->"
END = "<!-- index:end -->"
REQUIRED = ("Link", "Difficulty", "Pattern", "Time", "Space", "Solved")
PLATFORMS = {"leetcode": "LeetCode", "codeforces": "Codeforces"}
NAME_RE = re.compile(r"^(lc\d{4}|cf\d{4}[a-z]\d?)_[a-z0-9_]+$")
DOCSTRING_RE = re.compile(r'\s*"""(.*?)"""', re.DOTALL)
FIELD_RE = re.compile(r"^(\w+):\s*(.*)$")
PLACEHOLDER_TEST = "Replace this with the examples"


@dataclass(frozen=True)
class Solution:
    platform: str
    path: Path
    title: str
    fields: dict[str, str]


def parse_header(text: str) -> tuple[str, dict[str, str]] | None:
    """Return the title line and the `Field: value` lines of a module docstring."""
    match = DOCSTRING_RE.match(text)
    if match is None:
        return None
    lines = [line.strip() for line in match.group(1).strip().splitlines()]
    if not lines:
        return None
    fields: dict[str, str] = {}
    for line in lines[1:]:
        field = FIELD_RE.match(line)
        if field is not None:
            fields[field.group(1)] = field.group(2).strip()
    return lines[0], fields


def check_file(platform: str, path: Path, root: Path = ROOT) -> tuple[Solution | None, list[str]]:
    """Validate one solution file and its test. Returns the solution (if parseable) and errors."""
    rel = path.relative_to(root).as_posix()
    if NAME_RE.match(path.stem) is None:
        return None, [f"{rel}: name it like lc0001_two_sum or cf0004a_watermelon (use new.py)"]
    text = path.read_text(encoding="utf-8")
    header = parse_header(text)
    if header is None:
        return None, [f"{rel}: missing the header docstring (use scripts/new.py)"]
    title, fields = header
    errors = [
        f"{rel}: fill in '{name}:' in the header"
        for name in REQUIRED
        if fields.get(name, "").upper() in {"", "TODO"}
    ]
    if "raise NotImplementedError" in text:
        errors.append(f"{rel}: not solved yet (still raises NotImplementedError)")
    test = root / "tests" / platform / f"test_{path.stem}.py"
    test_rel = test.relative_to(root).as_posix()
    if not test.exists():
        errors.append(f"{rel}: missing its test, {test_rel}")
    else:
        test_text = test.read_text(encoding="utf-8")
        if "def test_" not in test_text:
            errors.append(f"{test_rel}: has no test functions")
        elif PLACEHOLDER_TEST in test_text:
            errors.append(f"{test_rel}: replace the placeholder with the problem's examples")
    return Solution(platform, path, title, fields), errors


def collect(root: Path = ROOT) -> tuple[list[Solution], list[str]]:
    solutions: list[Solution] = []
    errors: list[str] = []
    for platform in PLATFORMS:
        for path in sorted((root / "src" / "dsa" / platform).glob("*.py")):
            if path.name == "__init__.py":
                continue
            solution, file_errors = check_file(platform, path, root)
            errors.extend(file_errors)
            if solution is not None:
                solutions.append(solution)
    return solutions, errors


def render_index(solutions: list[Solution]) -> str:
    """Markdown summary and table of solved problems."""
    if not solutions:
        return "_Nothing solved yet._"
    platforms = Counter(PLATFORMS[s.platform] for s in solutions)
    patterns = Counter(s.fields["Pattern"] for s in solutions)
    by_platform = " · ".join(f"{name}: {count}" for name, count in sorted(platforms.items()))
    by_pattern = " · ".join(f"{name} {count}" for name, count in patterns.most_common())
    rows = [
        "| Problem | Difficulty | Pattern | Time | Space | Solved | Code |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in solutions:
        code = s.path.relative_to(ROOT).as_posix() if s.path.is_relative_to(ROOT) else s.path.name
        f = s.fields
        rows.append(
            f"| [{s.title}]({f['Link']}) | {f['Difficulty']} | {f['Pattern']} | {f['Time']} "
            f"| {f['Space']} | {f['Solved']} | [code]({code}) |"
        )
    return "\n".join(
        [
            f"**Solved: {len(solutions)}** ({by_platform})",
            "",
            f"By pattern: {by_pattern}",
            "",
            *rows,
        ]
    )


def with_index(readme: str, index: str) -> str:
    """Replace the text between the index markers."""
    before, rest = readme.split(START, 1)
    _, after = rest.split(END, 1)
    return f"{before}{START}\n{index}\n{END}{after}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="don't rewrite the README index")
    args = parser.parse_args(argv)

    solutions, errors = collect()
    for error in errors:
        print(error, file=sys.stderr)

    current = README.read_text(encoding="utf-8")
    updated = with_index(current, render_index(solutions))
    if updated != current:
        if args.check:
            errors.append("README index is out of date: run python scripts/check_solutions.py")
            print(errors[-1], file=sys.stderr)
        else:
            README.write_text(updated, encoding="utf-8", newline="\n")
            print("Updated the README index. Stage README.md and commit again.")
            return 1
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
