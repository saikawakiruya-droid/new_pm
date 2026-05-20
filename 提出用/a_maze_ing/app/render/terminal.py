"""Terminal ASCII renderer with optional interactive controls.

Controls (only when stdin and stdout are a TTY):

* ``r`` - regenerate a new maze
* ``p`` - show/hide the shortest path
* ``c`` - cycle the wall colour
* ``q`` - quit
"""

import sys
from typing import List, Set, Tuple

from mazegen import MazeError, MazeGenerator
from mazegen.codec import DIRECTIONS, WALL_E, WALL_N, WALL_S, WALL_W

Cell = Tuple[int, int]

_COLORS = ["", "\033[36m", "\033[32m", "\033[35m", "\033[33m"]
_RESET = "\033[0m"


def _path_cells(gen: MazeGenerator) -> Set[Cell]:
    """Return the set of cells the solution path walks through."""
    cells: Set[Cell] = set()
    x, y = gen.entry
    cells.add((x, y))
    for step in gen.solution:
        dx, dy, _bit, _opp = DIRECTIONS[step]
        x, y = x + dx, y + dy
        cells.add((x, y))
    return cells


def _marker(
    gen: MazeGenerator,
    cell: Cell,
    path: Set[Cell],
    show_path: bool,
) -> str:
    if cell == gen.entry:
        return "E"
    if cell == gen.exit:
        return "X"
    if cell in gen.blocked:
        return "#"
    if show_path and cell in path:
        return "*"
    return " "


def render(gen: MazeGenerator, show_path: bool, color: int) -> str:
    """Return the maze as a printable ASCII string."""
    grid = gen.grid
    path = _path_cells(gen) if show_path else set()
    lines: List[str] = []

    top = ""
    for x in range(gen.width):
        top += "+" + ("---" if grid[0][x] & WALL_N else "   ")
    lines.append(top + "+")

    for y in range(gen.height):
        mid = ""
        for x in range(gen.width):
            mid += "|" if grid[y][x] & WALL_W else " "
            mid += " " + _marker(gen, (x, y), path, show_path) + " "
        last = grid[y][gen.width - 1]
        mid += "|" if last & WALL_E else " "
        lines.append(mid)

        bottom = ""
        for x in range(gen.width):
            bottom += "+" + ("---" if grid[y][x] & WALL_S else "   ")
        lines.append(bottom + "+")

    text = "\n".join(lines)
    if 0 < color < len(_COLORS):
        text = _COLORS[color] + text + _RESET
    return text


def run_terminal(gen: MazeGenerator) -> None:
    """Render the maze and, on a TTY, offer interactive controls."""
    show_path = True
    color = 0
    interactive = sys.stdin.isatty() and sys.stdout.isatty()

    print(render(gen, show_path, color))
    if not interactive:
        return

    print("[r]egenerate  [p]ath  [c]olour  [q]uit")
    while True:
        try:
            choice = input("> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if choice == "q":
            return
        if choice == "p":
            show_path = not show_path
        elif choice == "c":
            color = (color + 1) % len(_COLORS)
        elif choice == "r":
            try:
                gen.generate()
            except MazeError as exc:
                print(f"Error: {exc}", file=sys.stderr)
                continue
        else:
            continue
        print(render(gen, show_path, color))
