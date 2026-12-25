"""Create a solution file and its test.

    python scripts/new.py leetcode 1 two-sum --difficulty Easy --pattern "Arrays and hashing"
    python scripts/new.py codeforces 4A watermelon --difficulty 800 --pattern Math

Anything left as TODO in the header has to be filled in before the commit hook lets it through.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CF_ID_RE = re.compile(r"(\d+)([A-Za-z]\d?)")


def snake(slug: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", slug.lower()).strip("_")


def title_case(slug: str) -> str:
    return " ".join(word.capitalize() for word in re.split(r"[-_\s]+", slug) if word)


def module_name(platform: str, problem_id: str, slug: str) -> str:
    """lc0001_two_sum for LeetCode 1, cf0004a_watermelon for Codeforces 4A."""
    if platform == "leetcode":
        if not problem_id.isdigit():
            msg = "LeetCode ids are numbers, for example 1"
            raise ValueError(msg)
        return f"lc{int(problem_id):04d}_{snake(slug)}"
    match = CF_ID_RE.fullmatch(problem_id)
    if match is None:
        msg = "Codeforces ids look like 4A or 1950B1"
        raise ValueError(msg)
    return f"cf{int(match.group(1)):04d}{match.group(2).lower()}_{snake(slug)}"


def function_name(slug: str) -> str:
    name = snake(slug)
    return name if name[:1].isalpha() else f"solve_{name}"


def leetcode_files(problem_id: str, slug: str, header: str) -> tuple[str, str, str]:
    func = function_name(slug)
    module = module_name("leetcode", problem_id, slug)
    solution = f"{header}\n\ndef {func}() -> None:\n    raise NotImplementedError\n"
    test = (
        f"import pytest\n\nfrom dsa.leetcode.{module} import {func}\n\n\n"
        f"def test_{func}() -> None:\n"
        f"    assert callable({func})\n"
        f'    pytest.fail("Replace this with the examples from the problem statement.")\n'
    )
    return module, solution, test


def codeforces_files(problem_id: str, slug: str, header: str) -> tuple[str, str, str]:
    module = module_name("codeforces", problem_id, slug)
    solution = (
        f"{header}\nimport sys\n\n\n"
        "def solve(data: str) -> str:\n    raise NotImplementedError\n\n\n"
        'if __name__ == "__main__":\n    sys.stdout.write(solve(sys.stdin.read()))\n'
    )
    test = (
        f"import pytest\n\nfrom dsa.codeforces.{module} import solve\n\n\n"
        "def test_solve() -> None:\n"
        "    assert callable(solve)\n"
        '    pytest.fail("Replace this with the examples from the problem statement.")\n'
    )
    return module, solution, test


def build_header(platform: str, problem_id: str, slug: str, difficulty: str, pattern: str) -> str:
    if platform == "leetcode":
        title = f"LeetCode {int(problem_id)}. {title_case(slug)}"
        link = f"https://leetcode.com/problems/{slug.lower()}/"
    else:
        match = CF_ID_RE.fullmatch(problem_id)
        if match is None:
            msg = "Codeforces ids look like 4A or 1950B1"
            raise ValueError(msg)
        contest, index = match.group(1), match.group(2).upper()
        title = f"Codeforces {contest}{index}. {title_case(slug)}"
        link = f"https://codeforces.com/problemset/problem/{contest}/{index}"
    return (
        f'"""{title}\n\n'
        f"Link: {link}\n"
        f"Difficulty: {difficulty}\n"
        f"Pattern: {pattern}\n"
        "Time: TODO\n"
        "Space: TODO\n"
        f"Solved: {date.today().isoformat()}\n"
        "Notes:\n"
        '"""\n'
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", choices=["leetcode", "codeforces"])
    parser.add_argument("id", help="LeetCode number (1) or Codeforces id (4A)")
    parser.add_argument("slug", help="problem slug, for example two-sum")
    parser.add_argument("--difficulty", default="TODO")
    parser.add_argument("--pattern", default="TODO")
    args = parser.parse_args(argv)
    platform: str = args.platform
    problem_id: str = args.id
    slug: str = args.slug

    try:
        header = build_header(platform, problem_id, slug, args.difficulty, args.pattern)
        make = leetcode_files if platform == "leetcode" else codeforces_files
        module, solution, test = make(problem_id, slug, header)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2

    solution_path = ROOT / "src" / "dsa" / platform / f"{module}.py"
    test_path = ROOT / "tests" / platform / f"test_{module}.py"
    for path, content in ((solution_path, solution), (test_path, test)):
        if path.exists():
            print(f"{path.relative_to(ROOT).as_posix()} already exists; not touching it.")
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"Created {path.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
