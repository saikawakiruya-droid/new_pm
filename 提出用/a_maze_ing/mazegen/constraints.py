"""Maze validity helpers: connectivity and corridor width.

These functions enforce the subject rules that cannot be guaranteed by
the carving step alone:

* every non-blocked cell stays reachable (no isolated cell);
* no open area is wider than two cells (no fully open 3x3 block).
"""

import random
from collections import deque
from typing import List, Optional, Set, Tuple

from .codec import DIRECTIONS
from .exceptions import MazeGenerationError

Grid = List[List[int]]
Cell = Tuple[int, int]


def reachable(
    grid: Grid,
    width: int,
    height: int,
    blocked: Set[Cell],
    start: Cell,
) -> Set[Cell]:
    """Return every cell reachable from *start* through open walls."""
    seen: Set[Cell] = {start}
    queue: deque[Cell] = deque([start])
    while queue:
        x, y = queue.popleft()
        for _name, (dx, dy, bit, _opp) in DIRECTIONS.items():
            if grid[y][x] & bit:
                continue
            nx, ny = x + dx, y + dy
            if not (0 <= nx < width and 0 <= ny < height):
                continue
            if (nx, ny) in blocked or (nx, ny) in seen:
                continue
            seen.add((nx, ny))
            queue.append((nx, ny))
    return seen


def ensure_connectivity(
    grid: Grid,
    width: int,
    height: int,
    blocked: Set[Cell],
    rng: random.Random,
) -> None:
    """Carve extra walls until every non-blocked cell is reachable."""
    cells = [
        (x, y)
        for y in range(height)
        for x in range(width)
        if (x, y) not in blocked
    ]
    if not cells:
        return
    while True:
        seen = reachable(grid, width, height, blocked, cells[0])
        missing = [c for c in cells if c not in seen]
        if not missing:
            return
        progressed = False
        rng.shuffle(missing)
        for x, y in missing:
            for _name, (dx, dy, bit, opp) in DIRECTIONS.items():
                nx, ny = x + dx, y + dy
                if not (0 <= nx < width and 0 <= ny < height):
                    continue
                if (nx, ny) in blocked or (nx, ny) not in seen:
                    continue
                grid[y][x] &= ~bit
                grid[ny][nx] &= ~opp
                progressed = True
                break
            if progressed:
                break
        if not progressed:
            raise MazeGenerationError(
                "cannot connect the maze around the '42' pattern"
            )


def find_open_3x3(
    grid: Grid,
    width: int,
    height: int,
    blocked: Set[Cell],
) -> Optional[Cell]:
    """Return the top-left cell of a fully open 3x3 block, or ``None``."""
    for y in range(height - 2):
        for x in range(width - 2):
            cells = [
                (x + cx, y + cy) for cy in range(3) for cx in range(3)
            ]
            if any(c in blocked for c in cells):
                continue
            open_block = True
            for cy in range(3):
                for cx in range(2):
                    if grid[y + cy][x + cx] & DIRECTIONS["E"][2]:
                        open_block = False
            for cy in range(2):
                for cx in range(3):
                    if grid[y + cy][x + cx] & DIRECTIONS["S"][2]:
                        open_block = False
            if open_block:
                return (x, y)
    return None


def add_loops(
    grid: Grid,
    width: int,
    height: int,
    blocked: Set[Cell],
    rng: random.Random,
    fraction: float = 0.12,
) -> None:
    """Open extra walls to create loops (non-perfect maze).

    A wall is only removed when doing so does not create a fully open
    3x3 block, keeping corridors at most two cells wide.
    """
    walls: List[Tuple[int, int, int, int, int, int]] = []
    for y in range(height):
        for x in range(width):
            if (x, y) in blocked:
                continue
            for name in ("E", "S"):
                dx, dy, bit, opp = DIRECTIONS[name]
                nx, ny = x + dx, y + dy
                if not (0 <= nx < width and 0 <= ny < height):
                    continue
                if (nx, ny) in blocked:
                    continue
                if grid[y][x] & bit:
                    walls.append((x, y, nx, ny, bit, opp))
    rng.shuffle(walls)
    target = int(len(walls) * fraction)
    removed = 0
    for x, y, nx, ny, bit, opp in walls:
        if removed >= target:
            break
        grid[y][x] &= ~bit
        grid[ny][nx] &= ~opp
        if find_open_3x3(grid, width, height, blocked) is not None:
            grid[y][x] |= bit
            grid[ny][nx] |= opp
        else:
            removed += 1
