#!/usr/bin/env python3
import sys


def ft_command_quest() -> None:
    """`sys.argv` の内容を整形して表示するコマンドライン引数デモ。

    引数なしと有りの両方を扱い、プログラム名・受け取った引数の数・
    各引数の値・引数総数を順に出力する。`sys.argv` 自体が CLI 入力
    であり、エントリポイントから直接参照する設計。
    """
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")

    if len(sys.argv) == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len(sys.argv) - 1}")
        i = 1
        while i < len(sys.argv):
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1

    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    ft_command_quest()
