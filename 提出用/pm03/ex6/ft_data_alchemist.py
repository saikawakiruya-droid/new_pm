#!/usr/bin/env python3
import random


def ft_data_alchemist(players: list[str]) -> None:
    """リスト/辞書内包表記でプレイヤースコアを集計するアルケミデモ。

    全名前を `capitalize()` した新リスト、元から先頭大文字のみを残した
    リスト、ランダムスコアを割り振った dict、平均、平均超過者のみの
    dict を順に出力する。プレイヤー名はテスト時に差し替え可能なよう
    `__main__` 側で構築して渡す。
    """
    print("=== Game Data Alchemist ===")

    print(f"\nInitial list of players: {players}")

    all_capitalized: list[str] = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {all_capitalized}")

    capitalized_only: list[str] = [
        name for name in players if name == name.capitalize()
    ]
    print(f"New list of capitalized names only: {capitalized_only}")

    score_dict: dict[str, int] = {
        name: random.randint(1, 1000) for name in all_capitalized
    }
    print(f"\nScore dict: {score_dict}")

    average: float = round(sum(score_dict.values()) / len(score_dict), 2)
    print(f"Score average is {average}")

    high_scores: dict[str, int] = {
        name: score
        for name, score in score_dict.items()
        if score > average
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    players: list[str] = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]

    ft_data_alchemist(players)
