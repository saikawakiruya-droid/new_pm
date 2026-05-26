#!/usr/bin/env python3
import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")

    scores: list[int] = []
    invalid_count: int = 0
    for arg in sys.argv[1:]:
        try:
            value: int = int(arg)
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
            invalid_count += 1
            continue
        if not (0 <= value <= 100) or value % 5 != 0:
            print(f"Invalid score: {value}")
            invalid_count += 1
            continue
        scores.append(value)

    if not scores:
        print(f"Invalid scores discarded: {invalid_count}")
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
    print(f"Invalid scores discarded: {invalid_count}")
    print(f"Total players: {count}")
    print(f"Total score: {total}")
    print(f"Average score: {average}")
    print(f"High score: {high}")
    print(f"Low score: {low}")
    print(f"Score range: {score_range}")


if __name__ == "__main__":
    ft_score_analytics()
