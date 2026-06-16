#!/usr/bin/env python3
import typing


def ft_close_check(filename: str) -> None:
    """open()/close() の前後で f.closed を確認しながらファイルを読む。

    `with` を使わず明示的に close したうえで、close が本当に成功したかを
    `f.closed` 属性で検証する ex0 の確認用バリエーション。閉じた後に
    読み込もうとすると ValueError になることも併せて確認する。
    """
    print("=== Close Verification ===")
    print(f"Accessing file '{filename}'")

    f: typing.IO[str] | None = None
    try:
        f = open(filename, "r")
        print(f"[check] after open  : f.closed = {f.closed}")
        content: str = f.read()
        print("---")
        print(content, end="" if content.endswith("\n") else "\n")
        print("---")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return
    finally:
        if f is not None:
            print(f"[check] before close: f.closed = {f.closed}")
            f.close()
            print(f"[check] after close : f.closed = {f.closed}")
            print(f"File '{filename}' closed.")

    try:
        f.read()
    except ValueError as e:
        print(f"[check] read after close -> ValueError: {e}")


if __name__ == "__main__":
    filename: str = "ancient_fragment.txt"
    ft_close_check(filename)
