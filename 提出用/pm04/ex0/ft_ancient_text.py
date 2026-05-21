#!/usr/bin/env python3
import sys
import typing


def ft_ancient_text() -> None:
    """CLI 引数で指定されたファイルを読み込んで内容を出力する。

    `with` を使わず明示的に `open()` / `close()` を扱うのが本 ex の主題。
    引数数の検証・オープン失敗・読み込みを順に行い、`try/finally` で
    クローズを保証する。ファイル名は CLI から取得するため関数内で
    `sys.argv` を直接参照する設計。
    """
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    try:
        f: typing.IO = open(filename, "r")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return

    try:
        content: str = f.read()
        print("---")
        print(content, end="" if content.endswith("\n") else "\n")
        print("---")
    finally:
        f.close()
        print(f"File '{filename}' closed.")


if __name__ == "__main__":
    ft_ancient_text()
