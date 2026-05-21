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
    picks: list[str] = random.sample(ACHIEVEMENTS, count)
    return set(picks)


def ft_achievement_tracker(names: list[str]) -> None:
    """各プレイヤーの実績集合を生成し、集合演算で集計表示する。

    プレイヤー名のリストを受け取り、それぞれにランダムな実績集合を
    付与した上で全体集合・共通集合・各プレイヤー固有集合・各プレイヤー
    の未取得集合を順に出力する。プレイヤー名はテスト時に差し替え可能
    なよう `__main__` 側で構築して渡す。
    """
    print("=== Achievement Tracker System ===")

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
    names: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]

    ft_achievement_tracker(names)
