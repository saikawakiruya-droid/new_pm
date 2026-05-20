#!/usr/bin/env python3
"""FuncMage ex1 - Higher Realm.

Higher-order functions: a ``Spell`` is a Callable that takes a target
name and a power and returns a message. The modifiers below combine,
amplify, gate, or sequence spells while keeping the result Callable.
"""

from collections.abc import Callable

Spell = Callable[[str, int], str]


def fireball(target: str, power: int) -> str:
    """Sample offensive spell."""
    return f"Fireball hits {target} for {power}"


def heal(target: str, power: int) -> str:
    """Sample healing spell."""
    return f"Heal restores {target} for {power} HP"


def shield(target: str, power: int) -> str:
    """Sample protective spell."""
    return f"Shield protects {target} with {power} barrier"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    """Return a spell that runs both spells with the same args."""
    if not (callable(spell1) and callable(spell2)):
        raise TypeError("Both arguments must be callable spells")

    def combined(target: str, power: int) -> tuple:
        return (spell1(target, power), spell2(target, power))

    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    """Return a spell that calls ``base_spell`` with power multiplied."""
    if not callable(base_spell):
        raise TypeError("base_spell must be callable")

    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(
    condition: Callable, spell: Callable
) -> Callable:
    """Cast ``spell`` only when ``condition(target, power)`` is True."""
    if not (callable(condition) and callable(spell)):
        raise TypeError("condition and spell must be callable")

    def gated(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return gated


def spell_sequence(spells: list[Callable]) -> Callable:
    """Return a spell that calls each spell with the same args."""
    for s in spells:
        if not callable(s):
            raise TypeError("All elements must be callable spells")

    def sequenced(target: str, power: int) -> list:
        return [s(target, power) for s in spells]

    return sequenced


if __name__ == "__main__":
    print("Testing spell combiner...")
    combo = spell_combiner(fireball, heal)
    fb_msg, heal_msg = combo("Dragon", 50)
    print(f"Combined: {fb_msg} | {heal_msg}")

    print("Testing power amplifier...")
    big_fire = power_amplifier(fireball, 3)
    print(f"Original: {fireball('Goblin', 10)}")
    print(f"Amplified: {big_fire('Goblin', 10)}")

    print("Testing conditional caster...")
    only_strong = conditional_caster(
        lambda t, p: p >= 50, fireball
    )
    print(f"Strong cast: {only_strong('Orc', 75)}")
    print(f"Weak cast:   {only_strong('Orc', 20)}")

    print("Testing spell sequence...")
    chain = spell_sequence([fireball, heal, shield])
    for result in chain("Hero", 40):
        print(f"  -> {result}")
