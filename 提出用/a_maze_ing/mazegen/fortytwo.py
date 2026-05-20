"""The mandatory visible ``42`` pattern.

The pattern is drawn with fully closed cells (mask ``0xF``) that are
excluded from carving and from the solution path.  Each digit is a
3x5 bitmap; the two digits are separated by one empty column.
"""

from typing import List, Set, Tuple

from .exceptions import FortyTwoTooSmallError

Cell = Tuple[int, int]

_GLYPHS = {
    "4": ["101", "101", "111", "001", "001"],
    "2": ["111", "001", "111", "100", "111"],
}

_PATTERN_W = 7   # 3 + 1 gap + 3
_PATTERN_H = 5
_MARGIN = 1

MIN_WIDTH = _PATTERN_W + 2 * _MARGIN   # 9
MIN_HEIGHT = _PATTERN_H + 2 * _MARGIN  # 7


def _rows() -> List[str]:
    """Return the combined ``42`` bitmap rows (7 columns wide)."""
    return [
        _GLYPHS["4"][r] + "0" + _GLYPHS["2"][r]
        for r in range(_PATTERN_H)
    ]


def fortytwo_cells(
    width: int,
    height: int,
    entry: Cell,
    exit_: Cell,
) -> Set[Cell]:
    """Return the set of cells forming a centered ``42`` pattern.

    Raises:
        FortyTwoTooSmallError: if the maze is too small for the
            pattern, or if the pattern would cover the entry/exit.
    """
    if width < MIN_WIDTH or height < MIN_HEIGHT:
        raise FortyTwoTooSmallError(
            f"maze {width}x{height} is smaller than the minimum "
            f"{MIN_WIDTH}x{MIN_HEIGHT} required for the '42' pattern"
        )
    ox = (width - _PATTERN_W) // 2
    oy = (height - _PATTERN_H) // 2
    cells: Set[Cell] = set()
    rows = _rows()
    for r in range(_PATTERN_H):
        for c in range(_PATTERN_W):
            if rows[r][c] == "1":
                cells.add((ox + c, oy + r))
    if entry in cells or exit_ in cells:
        raise FortyTwoTooSmallError(
            "the '42' pattern would overlap the entry or the exit"
        )
    return cells
