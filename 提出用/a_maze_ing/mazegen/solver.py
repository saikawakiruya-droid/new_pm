"""Shortest path solver (breadth-first search)."""

from collections import deque
from typing import Dict, List, Optional, Set, Tuple

from .codec import DIRECTIONS
from .exceptions import MazeGenerationError

Grid = List[List[int]]
Cell = Tuple[int, int]


def shortest_path(
    grid: Grid,
    width: int,
    height: int,
    entry: Cell,
    exit_: Cell,
    blocked: Set[Cell],
) -> List[str]:
    """Return the shortest entry->exit path as ``N``/``E``/``S``/``W``.

    Raises:
        MazeGenerationError: if the exit cannot be reached.
    """
    if entry in blocked or exit_ in blocked:
        raise MazeGenerationError("entry or exit lies on the '42' pattern")
    prev: Dict[Cell, Optional[Tuple[str, Cell]]] = {entry: None}
    queue: deque[Cell] = deque([entry])
    while queue:
        x, y = queue.popleft()
        if (x, y) == exit_:
            break
        for name, (dx, dy, bit, _opp) in DIRECTIONS.items():
            if grid[y][x] & bit:
                continue
            nx, ny = x + dx, y + dy
            if not (0 <= nx < width and 0 <= ny < height):
                continue
            if (nx, ny) in blocked or (nx, ny) in prev:
                continue
            prev[(nx, ny)] = (name, (x, y))
            queue.append((nx, ny))
    if exit_ not in prev:
        raise MazeGenerationError("no path between entry and exit")
    path: List[str] = []
    cursor: Cell = exit_
    step = prev[cursor]
    while step is not None:
        name, parent = step
        path.append(name)
        cursor = parent
        step = prev[cursor]
    path.reverse()
    return path
