#!/usr/bin/env python3
"""FuncMage ex4 - Master's Tower.

Decorators of three flavors: a simple timer, a parametrized power
validator (decorator factory), and a retry decorator. Combined on a
:class:`MageGuild` that also exposes a ``@staticmethod`` validator.
"""

from collections.abc import Callable
from typing import Any
import functools
import time


def spell_timer(func: Callable) -> Callable:
    """Print timing info around the wrapped spell call."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result

    return wrapper


def power_validator(min_power: int) -> Callable:
    """Decorator factory that blocks calls when power < min_power.

    The wrapped callable's ``power`` argument is located either by
    keyword or as the *last positional argument* (which is the
    pm10 PDF convention for both free functions ``func(power, ...)``
    and methods ``method(self, ..., power)``).
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if "power" in kwargs:
                power = kwargs["power"]
            elif args:
                power = args[-1]
            else:
                raise TypeError(
                    f"{func.__name__} requires a 'power' argument"
                )
            if not isinstance(power, int) or power < min_power:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:
    """Decorator factory that retries the wrapped call on Exception."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == max_attempts:
                        return (
                            "Spell casting failed after "
                            f"{max_attempts} attempts"
                        )
                    print(
                        "Spell failed, retrying... "
                        f"(attempt {attempt}/{max_attempts})"
                    )
            return None

        return wrapper

    return decorator


class MageGuild:
    """Guild membership and spell casting with decorated methods."""

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """Mage names: >=3 chars, letters and spaces only."""
        if not isinstance(name, str) or len(name) < 3:
            return False
        return all(c.isalpha() or c.isspace() for c in name)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        """Cast a spell. Requires power >= 10."""
        return f"Successfully cast {spell_name} with {power} power"


# --- demo spells used by the __main__ block ---------------------------

@spell_timer
def fireball_demo(target: str) -> str:
    """Pretend to cast a slow fireball at ``target``."""
    time.sleep(0.1)
    return f"Fireball cast on {target}!"


_fail_counter = {"calls": 0}


@retry_spell(3)
def flaky_spell() -> str:
    """A spell that always fails to demonstrate retry behavior."""
    _fail_counter["calls"] += 1
    raise RuntimeError("Spell misfired")


@retry_spell(3)
def waaaaaaagh() -> str:
    """A spell that always succeeds on the first try."""
    return "Waaaaaaagh spelled !"


if __name__ == "__main__":
    print("Testing spell timer...")
    result = fireball_demo("Dragon")
    print(f"Result: {result}")

    print("Testing retrying spell (always fails)...")
    print(flaky_spell())

    print("Testing retrying spell (always succeeds)...")
    print(waaaaaaagh())

    print("Testing MageGuild...")
    print(MageGuild.validate_mage_name("Merlin"))
    print(MageGuild.validate_mage_name("Xy"))
    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Ember", 5))
