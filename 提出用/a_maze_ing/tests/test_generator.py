"""End-to-end tests for :class:`MazeGenerator`."""

from typing import List, Tuple

import pytest

from mazegen import MazeGenerator, MazeParameterError
from mazegen.codec import DIRECTIONS

Grid = List[List[int]]
Cell = Tuple[int, int]


def _coherent(grid: Grid) -> bool:
    """Replicate ``output_validator.py`` neighbour-wall check."""
    h = len(grid)
    w = len(grid[0])
    for r in range(h):
        for c in range(w):
            v = grid[r][c]
            if r >= 1 and v & 1 != (grid[r - 1][c] >> 2) & 1:
                return False
            if c < w - 1 and (v >> 1) & 1 != (grid[r][c + 1] >> 3) & 1:
                return False
            if r < h - 1 and (v >> 2) & 1 != grid[r + 1][c] & 1:
                return False
            if c >= 1 and (v >> 3) & 1 != (grid[r][c - 1] >> 1) & 1:
                return False
    return True


def _walk(gen: MazeGenerator) -> Cell:
    """Follow the solution from the entry and return the end cell."""
    x, y = gen.entry
    grid = gen.grid
    for step in gen.solution:
        dx, dy, bit, _opp = DIRECTIONS[step]
        assert grid[y][x] & bit == 0, "path crosses a closed wall"
        x, y = x + dx, y + dy
    return (x, y)


@pytest.mark.parametrize("algorithm", ["backtracker", "prim", "kruskal"])
def test_coherent_and_solved(algorithm: str) -> None:
    gen = MazeGenerator(
        20, 15, (0, 0), (19, 14), seed=7, algorithm=algorithm
    )
    gen.generate()
    assert _coherent(gen.grid)
    assert _walk(gen) == gen.exit
    assert gen.blocked, "the '42' pattern must be embedded"
    assert not gen.fortytwo_skipped


def test_seed_reproducible() -> None:
    a = MazeGenerator(25, 20, (0, 0), (24, 19), seed=123)
    a.generate()
    b = MazeGenerator(25, 20, (0, 0), (24, 19), seed=123)
    b.generate()
    assert a.grid == b.grid
    assert a.solution == b.solution


def test_non_perfect_is_coherent() -> None:
    gen = MazeGenerator(
        24, 18, (0, 0), (23, 17), perfect=False, seed=99
    )
    gen.generate()
    assert _coherent(gen.grid)
    assert _walk(gen) == gen.exit


def test_small_maze_skips_fortytwo() -> None:
    gen = MazeGenerator(5, 5, (0, 0), (4, 4), seed=1)
    gen.generate()
    assert gen.fortytwo_skipped
    assert not gen.blocked
    assert _coherent(gen.grid)
    assert _walk(gen) == gen.exit


def test_invalid_parameters() -> None:
    with pytest.raises(MazeParameterError):
        MazeGenerator(10, 10, (0, 0), (0, 0))          # same
    with pytest.raises(MazeParameterError):
        MazeGenerator(10, 10, (5, 5), (9, 0))          # not border
    with pytest.raises(MazeParameterError):
        MazeGenerator(10, 10, (0, 0), (99, 0))         # out of bounds
    with pytest.raises(MazeParameterError):
        MazeGenerator(0, 10, (0, 0), (0, 9))           # bad size
