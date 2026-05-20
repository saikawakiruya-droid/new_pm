"""Output file writer.

File layout (every line terminated by ``\\n``)::

    <hex row 0>
    ...
    <hex row H-1>
    <empty line>
    <entry x,y>
    <exit x,y>
    <shortest path as N/E/S/W>
"""

from typing import List, Tuple


def write_maze(
    path: str,
    hex_rows: List[str],
    entry: Tuple[int, int],
    exit_: Tuple[int, int],
    path_dirs: List[str],
) -> None:
    """Write the maze and its solution to *path*.

    Raises:
        OSError: if the file cannot be written.
    """
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        for row in hex_rows:
            handle.write(row + "\n")
        handle.write("\n")
        handle.write(f"{entry[0]},{entry[1]}\n")
        handle.write(f"{exit_[0]},{exit_[1]}\n")
        handle.write("".join(path_dirs) + "\n")
