#!/usr/bin/env python3
import sys


def ft_score_analytics() -> None:
    """CLI 引数のスコア列を集計して表示するアナリティクスデモ。

    `sys.argv[1:]` を整数として解釈し、不正値はメッセージ付きで破棄。
    有効値が 1 つ以上あれば合計・人数・平均・最高・最低・レンジを
    出力する。スコア入力は CLI から取得するため関数内で `sys.argv`
    を直接参照する設計。
    """
    print("=== Player Score Analytics ===")

    scores: list[int] = []
    for arg in sys.argv[1:]:
        try:
            scores.append(int(arg))
        except ValueError:
            print(f"Invalid parameter: '{arg}'")

    if not scores:
        print(
            "No scores provided. Usage: "
            "python3 ft_score_analytics.py <score1> <score2> ..."
        )
        return

    total: int = sum(scores)
    high: int = max(scores)
    low: int = min(scores)
    count: int = len(scores)
    average: float = total / count
    score_range: int = high - low

    print(f"Scores processed: {scores}")
    print(f"Total players: {count}")
    print(f"Total score: {total}")
    print(f"Average score: {average}")
    print(f"High score: {high}")
    print(f"Low score: {low}")
    print(f"Score range: {score_range}")


if __name__ == "__main__":
    ft_score_analytics()
