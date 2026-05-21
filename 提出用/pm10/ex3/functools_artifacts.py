#!/usr/bin/env python3
"""FuncMage ex3 - Ancient Library.

functools and operator artifacts: ``reduce`` for aggregation,
``partial`` for pre-bound spells, ``lru_cache`` for memoization,
and ``singledispatch`` for type-based dispatching.
"""

from collections.abc import Callable
from typing import Any
import functools
import operator


OPS: dict[str, Callable[[int, int], int]] = {
    "add": operator.add,
    "multiply": operator.mul,
    "max": max,
    "min": min,
}


def spell_reducer(spells: list[int], operation: str) -> int:
    """Reduce ``spells`` with the operator named by ``operation``."""
    if operation not in OPS:
        raise ValueError(f"Unknown operation: {operation}")
    if not spells:
        return 0
    return functools.reduce(OPS[operation], spells)


def base_enchantment(power: int, element: str, target: str) -> str:
    """Sample base enchantment used to build partial spells."""
    return f"{element} enchantment on {target} (+{power})"


def partial_enchanter(
    base: Callable[..., str],
) -> dict[str, Callable]:
    """Return three element-bound enchanters built with partial."""
    return {
        "fire": functools.partial(base, 50, "fire"),
        "ice": functools.partial(base, 50, "ice"),
        "lightning": functools.partial(base, 50, "lightning"),
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    """Fibonacci with lru_cache memoization."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


@functools.singledispatch
def _cast(spell: Any) -> str:
    """Default cast dispatcher: unknown spell types."""
    return "Unknown spell type"


@_cast.register
def _cast_int(spell: int) -> str:
    return f"Damage spell: {spell} damage"


@_cast.register
def _cast_str(spell: str) -> str:
    return f"Enchantment: {spell}"


@_cast.register
def _cast_list(spell: list) -> str:
    return f"Multi-cast: {len(spell)} spells"


def spell_dispatcher() -> Callable[[Any], str]:
    """Return the singledispatch caster."""
    return _cast


if __name__ == "__main__":
    print("Testing spell reducer...")
    nums = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(nums, 'add')}")
    print(f"Product: {spell_reducer(nums, 'multiply')}")
    print(f"Max: {spell_reducer(nums, 'max')}")
    print(f"Min: {spell_reducer(nums, 'min')}")
    print(f"Empty sum: {spell_reducer([], 'add')}")

    print("Testing partial enchanter...")
    enchanters = partial_enchanter(base_enchantment)
    print(enchanters["fire"]("sword"))
    print(enchanters["ice"]("shield"))
    print(enchanters["lightning"]("bow"))

    print("Testing memoized fibonacci...")
    for n in (0, 1, 10, 15):
        print(f"Fib({n}): {memoized_fibonacci(n)}")
    print(f"Cache info: {memoized_fibonacci.cache_info()}")

    print("Testing spell dispatcher...")
    cast = spell_dispatcher()
    print(cast(42))
    print(cast("fireball"))
    print(cast(["fire", "ice", "lightning"]))
    print(cast(3.14))
