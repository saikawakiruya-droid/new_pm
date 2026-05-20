"""Exception hierarchy for the mazegen package.

All maze related errors derive from :class:`MazeError` so callers can
catch every failure with a single ``except`` clause and never crash.
"""


class MazeError(Exception):
    """Base class for every maze related error."""


class ConfigError(MazeError):
    """Raised when the configuration file is missing or invalid."""


class MazeParameterError(MazeError):
    """Raised when maze parameters (size, entry, exit) are not usable."""


class MazeGenerationError(MazeError):
    """Raised when a maze cannot be generated or stays inconsistent."""


class FortyTwoTooSmallError(MazeError):
    """Raised when the maze is too small to draw the ``42`` pattern.

    The caller is expected to turn this into a warning and keep the
    maze without the pattern, as required by the subject.
    """
