"""Wall encoding helpers.

Each cell stores its four walls in a 4 bit mask.  A bit set to ``1``
means the wall is **closed** (present); ``0`` means it is open.

====  =========  ======
bit   direction  weight
====  =========  ======
0     North      1
1     East       2
2     South      4
3     West       8
====  =========  ======

This matches the bundled ``output_validator.py`` exactly.
"""

from typing import Dict, Tuple

WALL_N: int = 1
WALL_E: int = 2
WALL_S: int = 4
WALL_W: int = 8

FULL_MASK: int = WALL_N | WALL_E | WALL_S | WALL_W  # 0xF

# name -> (dx, dy, own_bit, opposite_bit)
DIRECTIONS: Dict[str, Tuple[int, int, int, int]] = {
    "N": (0, -1, WALL_N, WALL_S),
    "E": (1, 0, WALL_E, WALL_W),
    "S": (0, 1, WALL_S, WALL_N),
    "W": (-1, 0, WALL_W, WALL_E),
}


def mask_to_hex(mask: int) -> str:
    """Return the upper-case hexadecimal digit for *mask* (0..15)."""
    if not 0 <= mask <= 0xF:
        raise ValueError(f"wall mask out of range: {mask}")
    return format(mask, "X")


def hex_to_mask(char: str) -> int:
    """Return the integer wall mask for a single hexadecimal *char*."""
    return int(char, 16)
