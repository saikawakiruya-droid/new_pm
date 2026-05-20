#!/usr/bin/env python3
"""A-Maze-ing - maze generator entry point.

Usage::

    python3 a_maze_ing.py config.txt

The program never crashes on bad input: every error is reported with a
clear message and a non-zero exit status.
"""

import sys
from typing import List

from app.config_loader import ConfigLoader
from app.render.terminal import run_terminal
from app.writer import write_maze
from mazegen import ConfigError, MazeError, MazeGenerator


def main(argv: List[str]) -> int:
    """Run the program and return the process exit code."""
    if len(argv) != 2:
        print(f"Usage: {argv[0]} <config_file>", file=sys.stderr)
        return 2

    try:
        cfg = ConfigLoader.load(argv[1])
    except ConfigError as exc:
        print(f"Config error: {exc}", file=sys.stderr)
        return 1

    try:
        gen = MazeGenerator(
            cfg.width,
            cfg.height,
            cfg.entry,
            cfg.exit,
            perfect=cfg.perfect,
            seed=cfg.seed,
            algorithm=cfg.algorithm,
        )
        gen.generate()
    except MazeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if gen.fortytwo_skipped:
        print(
            f"Warning: '42' pattern skipped - {gen.fortytwo_reason}",
            file=sys.stderr,
        )

    try:
        write_maze(
            cfg.output_file,
            gen.to_hex_rows(),
            cfg.entry,
            cfg.exit,
            gen.solution,
        )
    except OSError as exc:
        print(
            f"Error writing '{cfg.output_file}': {exc}",
            file=sys.stderr,
        )
        return 1

    print(
        f"Maze written to '{cfg.output_file}' "
        f"(seed={gen.used_seed}, {len(gen.solution)} steps)"
    )

    if cfg.display == "mlx":
        print(
            "MLX rendering is an optional extra and is not enabled; "
            "using the terminal renderer instead.",
            file=sys.stderr,
        )
    run_terminal(gen)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
