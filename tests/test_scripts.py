from pathlib import Path

import pytest
from check_solutions import check_file, parse_header, render_index, with_index
from new import build_header, codeforces_files, leetcode_files, module_name


@pytest.mark.parametrize(
    ("platform", "problem_id", "slug", "expected"),
    [
        ("leetcode", "1", "two-sum", "lc0001_two_sum"),
        ("leetcode", "217", "contains-duplicate", "lc0217_contains_duplicate"),
        ("codeforces", "4A", "watermelon", "cf0004a_watermelon"),
        ("codeforces", "1950B1", "some-problem", "cf1950b1_some_problem"),
    ],
)
def test_module_name(platform: str, problem_id: str, slug: str, expected: str) -> None:
    assert module_name(platform, problem_id, slug) == expected


def test_module_name_rejects_bad_ids() -> None:
    with pytest.raises(ValueError, match="numbers"):
        module_name("leetcode", "4A", "x")
    with pytest.raises(ValueError, match="look like"):
        module_name("codeforces", "abc", "x")


def test_new_header_starts_with_todos() -> None:
    header = build_header("leetcode", "1", "two-sum", "Easy", "Arrays and hashing")
    parsed = parse_header(header)
    assert parsed is not None
    title, fields = parsed
    assert title == "LeetCode 1. Two Sum"
    assert fields["Link"] == "https://leetcode.com/problems/two-sum/"
    assert fields["Time"] == "TODO"


def write_solution(root: Path, platform: str, module: str, solution: str, test: str) -> Path:
    path = root / "src" / "dsa" / platform / f"{module}.py"
    path.parent.mkdir(parents=True)
    path.write_text(solution, encoding="utf-8")
    test_path = root / "tests" / platform / f"test_{module}.py"
    test_path.parent.mkdir(parents=True)
    test_path.write_text(test, encoding="utf-8")
    return path


def test_fresh_files_fail_the_check(tmp_path: Path) -> None:
    header = build_header("leetcode", "1", "two-sum", "Easy", "Arrays and hashing")
    module, solution, test = leetcode_files("1", "two-sum", header)
    path = write_solution(tmp_path, "leetcode", module, solution, test)
    _, errors = check_file("leetcode", path, tmp_path)
    assert any("'Time:'" in e for e in errors)
    assert any("not solved yet" in e for e in errors)
    assert any("placeholder" in e for e in errors)


def test_finished_files_pass_the_check(tmp_path: Path) -> None:
    header = build_header("codeforces", "4A", "watermelon", "800", "Math")
    header = header.replace("Time: TODO", "Time: O(1)").replace("Space: TODO", "Space: O(1)")
    module, _, _ = codeforces_files("4A", "watermelon", header)
    solution = f'{header}\n\ndef solve(data: str) -> str:\n    return "YES"\n'
    test = "def test_solve() -> None:\n    assert True\n"
    path = write_solution(tmp_path, "codeforces", module, solution, test)
    solution_obj, errors = check_file("codeforces", path, tmp_path)
    assert errors == []
    assert solution_obj is not None
    assert "**Solved: 1** (Codeforces: 1)" in render_index([solution_obj])


def test_with_index_replaces_only_between_markers() -> None:
    readme = "intro\n<!-- index:start -->\nold\n<!-- index:end -->\noutro\n"
    assert (
        with_index(readme, "new") == "intro\n<!-- index:start -->\nnew\n<!-- index:end -->\noutro\n"
    )


def test_empty_index() -> None:
    assert render_index([]) == "_Nothing solved yet._"
