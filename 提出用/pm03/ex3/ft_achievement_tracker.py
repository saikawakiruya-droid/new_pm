import random


ACHIEVEMENTS: list[str] = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    count: int = random.randint(5, 9)
    picks: list[str] = random.sample(ACHIEVEMENTS, count)
    return set(picks)


def main() -> None:
    print("=== Achievement Tracker System ===")

    names: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]
    players: dict[str, set[str]] = {
        name: gen_player_achievements() for name in names
    }

    for name, achievements in players.items():
        print(f"Player {name}: {achievements}")

    all_distinct: set[str] = set()
    for achievements in players.values():
        all_distinct = all_distinct.union(achievements)
    print(f"\nAll distinct achievements: {all_distinct}")

    common: set[str] = set(ACHIEVEMENTS)
    for achievements in players.values():
        common = common.intersection(achievements)
    print(f"\nCommon achievements: {common}")

    print()
    for name, achievements in players.items():
        others: set[str] = set()
        for other_name, other_ach in players.items():
            if other_name != name:
                others = others.union(other_ach)
        unique: set[str] = achievements.difference(others)
        print(f"Only {name} has: {unique}")

    print()
    full_set: set[str] = set(ACHIEVEMENTS)
    for name, achievements in players.items():
        missing: set[str] = full_set.difference(achievements)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
