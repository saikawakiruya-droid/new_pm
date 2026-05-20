"""Passage carving algorithms.

Every function receives a grid whose cells are all fully closed
(``FULL_MASK``) and carves passages in place so that the non-blocked
cells form a spanning tree (a *perfect* maze).  ``blocked`` holds the
cells reserved for the ``42`` pattern and is never carved into.
"""

import random
from typing import List, Set, Tuple

from .codec import DIRECTIONS

Grid = List[List[int]]
Cell = Tuple[int, int]


def _free_neighbors(
    x: int,
    y: int,
    width: int,
    height: int,
    blocked: Set[Cell],
) -> List[Tuple[str, int, int, int, int]]:
    """Return the in-bounds, non-blocked neighbours of ``(x, y)``."""
    result: List[Tuple[str, int, int, int, int]] = []
    for name, (dx, dy, bit, opp) in DIRECTIONS.items():
        nx, ny = x + dx, y + dy
        if 0 <= nx < width and 0 <= ny < height:
            if (nx, ny) not in blocked:
                result.append((name, nx, ny, bit, opp))
    return result


def _carve(grid: Grid, x: int, y: int, nx: int, ny: int,
           bit: int, opp: int) -> None:
    """Open the wall shared by ``(x, y)`` and ``(nx, ny)``."""
    grid[y][x] &= ~bit
    grid[ny][nx] &= ~opp


def recursive_backtracker(
    grid: Grid,
    width: int,
    height: int,
    blocked: Set[Cell],
    rng: random.Random,
    start: Cell,
) -> None:
    """Carve a perfect maze using an iterative depth-first search."""
    stack: List[Cell] = [start]
    visited: Set[Cell] = {start}
    while stack:
        x, y = stack[-1]
        candidates = [
            n for n in _free_neighbors(x, y, width, height, blocked)
            if (n[1], n[2]) not in visited
        ]
        if not candidates:
            stack.pop()
            continue
        _, nx, ny, bit, opp = rng.choice(candidates)
        _carve(grid, x, y, nx, ny, bit, opp)
        visited.add((nx, ny))
        stack.append((nx, ny))


def randomized_prim(
    grid: Grid,
    width: int,
    height: int,
    blocked: Set[Cell],
    rng: random.Random,
    start: Cell,
) -> None:
    """Carve a perfect maze using randomized Prim's algorithm."""
    visited: Set[Cell] = {start}
    frontier: List[Tuple[Cell, int, int, int, int]] = []

    def push(cell: Cell) -> None:
        cx, cy = cell
        for name, nx, ny, bit, opp in _free_neighbors(
            cx, cy, width, height, blocked
        ):
            if (nx, ny) not in visited:
                frontier.append((cell, nx, ny, bit, opp))

    push(start)
    while frontier:
        idx = rng.randrange(len(frontier))
        (cx, cy), nx, ny, bit, opp = frontier.pop(idx)
        if (nx, ny) in visited:
            continue
        _carve(grid, cx, cy, nx, ny, bit, opp)
        visited.add((nx, ny))
        push((nx, ny))


def kruskal(
    grid: Grid,
    width: int,
    height: int,
    blocked: Set[Cell],
    rng: random.Random,
    start: Cell,
) -> None:
    """Carve a perfect maze using randomized Kruskal's algorithm."""
    parent: dict[Cell, Cell] = {}

    def find(cell: Cell) -> Cell:
        root = cell
        while parent[root] != root:
            root = parent[root]
        while parent[cell] != root:
            parent[cell], cell = root, parent[cell]
        return root

    edges: List[Tuple[Cell, Cell, int, int]] = []
    for y in range(height):
        for x in range(width):
            if (x, y) in blocked:
                continue
            parent[(x, y)] = (x, y)
            for name in ("E", "S"):
                dx, dy, bit, opp = DIRECTIONS[name]
                nx, ny = x + dx, y + dy
                if 0 <= nx < width and 0 <= ny < height:
                    if (nx, ny) not in blocked:
                        edges.append(((x, y), (nx, ny), bit, opp))
    rng.shuffle(edges)
    for (x, y), (nx, ny), bit, opp in edges:
        if find((x, y)) != find((nx, ny)):
            _carve(grid, x, y, nx, ny, bit, opp)
            parent[find((x, y))] = find((nx, ny))


ALGORITHMS = {
    "backtracker": recursive_backtracker,
    "prim": randomized_prim,
    "kruskal": kruskal,
}
