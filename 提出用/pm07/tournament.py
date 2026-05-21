"""ex2 test driver: round-robin tournament with per-Creature strategies."""

from ex0 import AquaFactory, CreatureFactory, FlameFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    AggressiveStrategy,
    BattleStrategy,
    DefensiveStrategy,
    InvalidStrategyError,
    NormalStrategy,
)


def label_factory(factory: CreatureFactory) -> str:
    if isinstance(factory, FlameFactory):
        return "Flameling"
    if isinstance(factory, AquaFactory):
        return "Aquabub"
    if isinstance(factory, HealingCreatureFactory):
        return "Healing"
    if isinstance(factory, TransformCreatureFactory):
        return "Transform"
    return type(factory).__name__


def label_strategy(strategy: BattleStrategy) -> str:
    return type(strategy).__name__.removesuffix("Strategy")


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    """Round-robin: every opponent fights every other opponent once."""
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory_a, strat_a = opponents[i]
            factory_b, strat_b = opponents[j]
            creature_a = factory_a.create_base()
            creature_b = factory_b.create_base()
            print("* Battle *")
            print(creature_a.describe())
            print("vs.")
            print(creature_b.describe())
            print("now fight!")
            try:
                strat_a.act(creature_a)
                strat_b.act(creature_b)
            except InvalidStrategyError as err:
                print(f"Battle error, aborting tournament: {err}")
                return


def run_tournament(
    name: str,
    opponents: list[tuple[CreatureFactory, BattleStrategy]],
) -> None:
    print(name)
    summary = ", ".join(
        f"({label_factory(f)}+{label_strategy(s)})" for f, s in opponents
    )
    print(f"[ {summary} ]")
    battle(opponents)


if __name__ == "__main__":
    run_tournament(
        "Tournament 0 (basic)",
        [
            (FlameFactory(), NormalStrategy()),
            (HealingCreatureFactory(), DefensiveStrategy()),
        ],
    )
    run_tournament(
        "Tournament 1 (error)",
        [
            (FlameFactory(), AggressiveStrategy()),
            (HealingCreatureFactory(), DefensiveStrategy()),
        ],
    )
    run_tournament(
        "Tournament 2 (multiple)",
        [
            (AquaFactory(), NormalStrategy()),
            (HealingCreatureFactory(), DefensiveStrategy()),
            (TransformCreatureFactory(), AggressiveStrategy()),
        ],
    )
