#!/usr/bin/env python3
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
    """`ACHIEVEMENTS` から 5〜9 個をランダム抽出した set を返す。"""
    count: int = random.randint(5, 9)
    return set(random.sample(ACHIEVEMENTS, count))


def ft_achievement_tracker(names: list[str]) -> None:
    """各プレイヤーの実績集合を生成し、集合演算で集計表示する。

    プレイヤー名 list `names` と同じ index に対応する実績 set list
    `sets` の並列 2 list で player → set の関連を表現する。dict は
    使わない（Authorized は set 系のみで、dict は ex4 のテーマなので
    ここで先取りしない）。両方の値が必要な走査では while + index を、
    set 値のみで足りる走査では `for s in sets:` を使い分ける。
    """
    print("=== Achievement Tracker System ===")

    sets: list[set[str]] = [gen_player_achievements() for _ in names]

    i: int = 0
    while i < len(names):
        print(f"Player {names[i]}: {sets[i]}")
        i += 1

    all_distinct: set[str] = set()
    for s in sets:
        all_distinct = all_distinct.union(s)
    print(f"\nAll distinct achievements: {all_distinct}")

    common: set[str] = set(ACHIEVEMENTS)
    for s in sets:
        common = common.intersection(s)
    print(f"\nCommon achievements: {common}")

    print()
    i = 0
    while i < len(names):
        others: set[str] = set()
        j: int = 0
        while j < len(sets):
            if j != i:
                others = others.union(sets[j])
            j += 1
        unique: set[str] = sets[i].difference(others)
        print(f"Only {names[i]} has: {unique}")
        i += 1

    print()
    full_set: set[str] = set(ACHIEVEMENTS)
    i = 0
    while i < len(names):
        missing: set[str] = full_set.difference(sets[i])
        print(f"{names[i]} is missing: {missing}")
        i += 1


if __name__ == "__main__":
    names: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]

    ft_achievement_tracker(names)
