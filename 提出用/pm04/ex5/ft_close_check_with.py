#!/usr/bin/env python3
import typing


def ft_close_check_with(filename: str) -> None:
    """with 文を使った場合の close を f.closed で確認する。

    `with` ブロックを抜けた時点でコンテキストマネージャが自動で close する
    ことを、ブロックの内と外で f.closed を見て検証する ex4（明示 close 版）の
    with 対応バリエーション。閉じた後に読み込もうとすると ValueError になる
    ことも併せて確認する。
    """
    print("=== Close Verification (with) ===")
    print(f"Accessing file '{filename}'")

    f: typing.IO[str]
    try:
        with open(filename, "r") as f:
            print(f"[check] inside with : f.closed = {f.closed}")
            content: str = f.read()
            print("---")
            print(content, end="" if content.endswith("\n") else "\n")
            print("---")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return

    print(f"[check] after with  : f.closed = {f.closed}")
    print(f"File '{filename}' closed.")

    try:
        f.read()
    except ValueError as e:
        print(f"[check] read after close -> ValueError: {e}")


if __name__ == "__main__":
    filename: str = "ancient_fragment.txt"
    ft_close_check_with(filename)
