"""Tests for the wall encoding helpers."""

import pytest

from mazegen.codec import FULL_MASK, hex_to_mask, mask_to_hex


def test_roundtrip() -> None:
    for mask in range(16):
        assert hex_to_mask(mask_to_hex(mask)) == mask


def test_full_mask_is_f() -> None:
    assert FULL_MASK == 0xF
    assert mask_to_hex(FULL_MASK) == "F"


def test_out_of_range() -> None:
    with pytest.raises(ValueError):
        mask_to_hex(16)
    with pytest.raises(ValueError):
        mask_to_hex(-1)
