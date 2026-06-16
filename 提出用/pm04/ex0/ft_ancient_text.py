#!/usr/bin/env python3
import sys
import typing


def ft_ancient_text() -> None:
    """CLI 引数で指定されたファイルを読み込んで内容を出力する。

    `with` を使わず明示的に `open()` / `close()` を扱うのが本 ex の主題。
    open〜read を 1 つの `try` にまとめ、`except OSError` で失敗を捕捉、
    `finally` でクローズを保証する。ファイル名は CLI から取得するため
    関数内で `sys.argv` を直接参照する設計。
    """
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    f: typing.IO[str] | None = None
    try:
        f = open(filename, "r")
        content: str = f.read()
        print("---")
        print(content, end="" if content.endswith("\n") else "\n")
        print("---")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
    finally:
        if f is not None:
            f.close()
            print(f"File '{filename}' closed.")


if __name__ == "__main__":
    ft_ancient_text()
