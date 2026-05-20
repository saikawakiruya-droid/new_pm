"""Configuration file loading and validation.

The file holds one ``KEY=VALUE`` pair per line.  Lines that are empty
or start with ``#`` are ignored.  Every parsing problem is reported as
:class:`mazegen.ConfigError` with the offending line number so the
program can fail cleanly instead of crashing.
"""

from dataclasses import dataclass
from typing import Dict, Optional, Tuple

from mazegen import ConfigError

REQUIRED_KEYS = ("WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE",
                 "PERFECT")
VALID_ALGORITHMS = ("backtracker", "prim", "kruskal")
VALID_DISPLAYS = ("terminal", "mlx")


@dataclass(frozen=True)
class MazeConfig:
    """Immutable, validated maze configuration."""

    width: int
    height: int
    entry: Tuple[int, int]
    exit: Tuple[int, int]
    output_file: str
    perfect: bool
    seed: Optional[int] = None
    algorithm: str = "backtracker"
    display: str = "terminal"


def _to_int(key: str, value: str, line_no: int) -> int:
    try:
        return int(value)
    except ValueError:
        raise ConfigError(
            f"line {line_no}: '{key}' must be an integer, got '{value}'"
        )


def _to_point(
    key: str, value: str, line_no: int
) -> Tuple[int, int]:
    parts = value.split(",")
    if len(parts) != 2:
        raise ConfigError(
            f"line {line_no}: '{key}' must be 'x,y', got '{value}'"
        )
    x = _to_int(key, parts[0].strip(), line_no)
    y = _to_int(key, parts[1].strip(), line_no)
    return (x, y)


def _to_bool(key: str, value: str, line_no: int) -> bool:
    low = value.strip().lower()
    if low in ("true", "1", "yes"):
        return True
    if low in ("false", "0", "no"):
        return False
    raise ConfigError(
        f"line {line_no}: '{key}' must be True or False, got '{value}'"
    )


class ConfigLoader:
    """Load a :class:`MazeConfig` from a configuration file."""

    @staticmethod
    def load(path: str) -> MazeConfig:
        """Parse *path* and return a validated :class:`MazeConfig`.

        Raises:
            ConfigError: file missing, bad syntax or invalid values.
        """
        raw: Dict[str, Tuple[str, int]] = {}
        try:
            with open(path, "r", encoding="utf-8") as handle:
                for line_no, line in enumerate(handle, start=1):
                    text = line.strip()
                    if not text or text.startswith("#"):
                        continue
                    if "=" not in text:
                        raise ConfigError(
                            f"line {line_no}: expected KEY=VALUE, "
                            f"got '{text}'"
                        )
                    key, value = text.split("=", 1)
                    raw[key.strip().upper()] = (value.strip(), line_no)
        except FileNotFoundError:
            raise ConfigError(f"configuration file not found: {path}")
        except OSError as exc:
            raise ConfigError(f"cannot read '{path}': {exc}")

        for key in REQUIRED_KEYS:
            if key not in raw:
                raise ConfigError(f"missing required key '{key}'")

        width = _to_int("WIDTH", *raw["WIDTH"])
        height = _to_int("HEIGHT", *raw["HEIGHT"])
        entry = _to_point("ENTRY", *raw["ENTRY"])
        exit_ = _to_point("EXIT", *raw["EXIT"])
        output_file = raw["OUTPUT_FILE"][0]
        if not output_file:
            raise ConfigError("'OUTPUT_FILE' must not be empty")
        perfect = _to_bool("PERFECT", *raw["PERFECT"])

        seed: Optional[int] = None
        if "SEED" in raw:
            seed = _to_int("SEED", *raw["SEED"])

        algorithm = raw.get("ALGORITHM", ("backtracker", 0))[0].lower()
        if algorithm not in VALID_ALGORITHMS:
            raise ConfigError(
                f"'ALGORITHM' must be one of {VALID_ALGORITHMS}"
            )

        display = raw.get("DISPLAY", ("terminal", 0))[0].lower()
        if display not in VALID_DISPLAYS:
            raise ConfigError(
                f"'DISPLAY' must be one of {VALID_DISPLAYS}"
            )

        return MazeConfig(
            width=width,
            height=height,
            entry=entry,
            exit=exit_,
            output_file=output_file,
            perfect=perfect,
            seed=seed,
            algorithm=algorithm,
            display=display,
        )
