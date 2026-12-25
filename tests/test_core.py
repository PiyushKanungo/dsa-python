import pytest

from example import add


@pytest.mark.parametrize(("a", "b", "expected"), [(1, 2, 3), (-1, 1, 0), (0, 0, 0)])
def test_add(a: int, b: int, expected: int) -> None:
    assert add(a, b) == expected
