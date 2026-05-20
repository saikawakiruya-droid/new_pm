"""The reusable :class:`MazeGenerator` class.

This module is pure logic: it performs no I/O, has no CLI dependency
and can be imported by any other project.

Coordinate system: ``(0, 0)`` is the top-left cell, ``x`` grows to the
right (columns) and ``y`` grows downward (rows).  Wall masks use
``bit0=N, bit1=E, bit2=S, bit3=W`` where ``1`` means a closed wall.
"""

import random
from typing import List, Optional, Set, Tuple

from .algorithms import ALGORITHMS
from .codec import FULL_MASK, mask_to_hex
from .constraints import add_loops, ensure_connectivity, find_open_3x3
from .exceptions import (
    FortyTwoTooSmallError,
    MazeGenerationError,
    MazeParameterError,
)
from .fortytwo import fortytwo_cells
from .solver import shortest_path

Cell = Tuple[int, int]
Grid = List[List[int]]


class MazeGenerator:
    """Generate a maze from parameters and expose its data.

    Example:
        >>> gen = MazeGenerator(20, 15, (0, 0), (19, 14), seed=42)
        >>> gen.generate()
        >>> rows = gen.to_hex_rows()
        >>> path = gen.solution
    """

    def __init__(
        self,
        width: int,
        height: int,
        entry: Cell,
        exit_: Cell,
        *,
        perfect: bool = True,
        seed: Optional[int] = None,
        algorithm: str = "backtracker",
    ) -> None:
        """Validate parameters and prepare the generator.

        Raises:
            MazeParameterError: for any unusable parameter.
        """
        if width < 1 or height < 1:
            raise MazeParameterError(
                f"maze size must be positive, got {width}x{height}"
            )
        if algorithm not in ALGORITHMS:
            raise MazeParameterError(
                f"unknown algorithm '{algorithm}'"
            )
        self._check_point("entry", entry, width, height)
        self._check_point("exit", exit_, width, height)
        if entry == exit_:
            raise MazeParameterError("entry and exit must differ")

        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit_
        self.perfect = perfect
        self.algorithm = algorithm
        if seed is None:
            seed = random.randrange(2 ** 32)
        self._used_seed = seed
        self._rng = random.Random(seed)
        self._grid: Grid = []
        self._blocked: Set[Cell] = set()
        self._solution: List[str] = []
        self.fortytwo_skipped = False
        self.fortytwo_reason = ""

    @staticmethod
    def _check_point(
        label: str, point: Cell, width: int, height: int
    ) -> None:
        """Ensure *point* is in bounds and on the outer border."""
        x, y = point
        if not (0 <= x < width and 0 <= y < height):
            raise MazeParameterError(
                f"{label} {point} is outside the maze bounds"
            )
        on_border = x in (0, width - 1) or y in (0, height - 1)
        if not on_border:
            raise MazeParameterError(
                f"{label} {point} must be on the maze border"
            )

    def generate(self) -> None:
        """Build the maze, embed ``42`` and compute the solution.

        Never raises :class:`FortyTwoTooSmallError`: when the pattern
        does not fit it is skipped and recorded in
        :attr:`fortytwo_skipped` / :attr:`fortytwo_reason`.
        """
        self._grid = [
            [FULL_MASK] * self.width for _ in range(self.height)
        ]
        try:
            self._blocked = fortytwo_cells(
                self.width, self.height, self.entry, self.exit
            )
            self.fortytwo_skipped = False
        except FortyTwoTooSmallError as exc:
            self._blocked = set()
            self.fortytwo_skipped = True
            self.fortytwo_reason = str(exc)

        start = self.entry
        if start in self._blocked:
            start = self._first_free()

        carve = ALGORITHMS[self.algorithm]
        carve(
            self._grid, self.width, self.height,
            self._blocked, self._rng, start,
        )
        ensure_connectivity(
            self._grid, self.width, self.height,
            self._blocked, self._rng,
        )
        if not self.perfect:
            add_loops(
                self._grid, self.width, self.height,
                self._blocked, self._rng,
            )
        offender = find_open_3x3(
            self._grid, self.width, self.height, self._blocked
        )
        if offender is not None:
            raise MazeGenerationError(
                f"open area wider than 2 cells at {offender}"
            )
        self._solution = shortest_path(
            self._grid, self.width, self.height,
            self.entry, self.exit, self._blocked,
        )

    def _first_free(self) -> Cell:
        """Return the first non-blocked cell (row-major order)."""
        for y in range(self.height):
            for x in range(self.width):
                if (x, y) not in self._blocked:
                    return (x, y)
        raise MazeGenerationError("every cell is blocked")

    def _require_generated(self) -> None:
        if not self._grid:
            raise MazeGenerationError("generate() has not been called")

    @property
    def grid(self) -> Grid:
        """A defensive copy of the wall-mask grid."""
        self._require_generated()
        return [row[:] for row in self._grid]

    @property
    def blocked(self) -> Set[Cell]:
        """A copy of the cells reserved for the ``42`` pattern."""
        return set(self._blocked)

    @property
    def solution(self) -> List[str]:
        """The shortest entry->exit path (``N``/``E``/``S``/``W``)."""
        self._require_generated()
        return list(self._solution)

    @property
    def used_seed(self) -> int:
        """The random seed actually used (for reproducibility)."""
        return self._used_seed

    def solve(self) -> List[str]:
        """Recompute and return the shortest path."""
        self._require_generated()
        self._solution = shortest_path(
            self._grid, self.width, self.height,
            self.entry, self.exit, self._blocked,
        )
        return list(self._solution)

    def to_hex_rows(self) -> List[str]:
        """Return each maze row as a string of hexadecimal digits."""
        self._require_generated()
        return [
            "".join(mask_to_hex(cell) for cell in row)
            for row in self._grid
        ]
