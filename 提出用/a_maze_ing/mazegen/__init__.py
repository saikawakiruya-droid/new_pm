"""mazegen - a reusable, importable maze generator.

Public API::

    from mazegen import MazeGenerator

All errors derive from :class:`MazeError`.
"""

from .exceptions import (
    ConfigError,
    FortyTwoTooSmallError,
    MazeError,
    MazeGenerationError,
    MazeParameterError,
)
from .generator import MazeGenerator

__all__ = [
    "MazeGenerator",
    "MazeError",
    "ConfigError",
    "MazeParameterError",
    "MazeGenerationError",
    "FortyTwoTooSmallError",
]

__version__ = "1.0.0"
