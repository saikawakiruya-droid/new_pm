"""Tests for the configuration loader."""

from pathlib import Path

import pytest

from app.config_loader import ConfigLoader
from mazegen import ConfigError

VALID = """\
# comment
WIDTH=12
HEIGHT=8
ENTRY=0,0
EXIT=11,7
OUTPUT_FILE=out.txt
PERFECT=False
SEED=5
ALGORITHM=prim
DISPLAY=terminal
"""


def _write(tmp_path: Path, text: str) -> str:
    path = tmp_path / "config.txt"
    path.write_text(text, encoding="utf-8")
    return str(path)


def test_valid_config(tmp_path: Path) -> None:
    cfg = ConfigLoader.load(_write(tmp_path, VALID))
    assert cfg.width == 12 and cfg.height == 8
    assert cfg.entry == (0, 0) and cfg.exit == (11, 7)
    assert cfg.output_file == "out.txt"
    assert cfg.perfect is False
    assert cfg.seed == 5
    assert cfg.algorithm == "prim"


def test_missing_file() -> None:
    with pytest.raises(ConfigError):
        ConfigLoader.load("does/not/exist.txt")


def test_missing_key(tmp_path: Path) -> None:
    with pytest.raises(ConfigError):
        ConfigLoader.load(_write(tmp_path, "WIDTH=10\n"))


def test_bad_integer(tmp_path: Path) -> None:
    bad = VALID.replace("WIDTH=12", "WIDTH=abc")
    with pytest.raises(ConfigError):
        ConfigLoader.load(_write(tmp_path, bad))


def test_bad_point(tmp_path: Path) -> None:
    bad = VALID.replace("ENTRY=0,0", "ENTRY=0")
    with pytest.raises(ConfigError):
        ConfigLoader.load(_write(tmp_path, bad))


def test_bad_line(tmp_path: Path) -> None:
    bad = VALID + "GARBAGE LINE\n"
    with pytest.raises(ConfigError):
        ConfigLoader.load(_write(tmp_path, bad))
