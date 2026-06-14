#!/usr/bin/env python3
import io
import sys


def ft_archive_creation() -> None:
    """読み込んだファイルの各行末に `#` を付けて任意のファイルへ保存する。

    `with` を使わず明示的に `open()` / `close()` を扱う ex0 拡張版。
    読み込み → 変換 → 対話入力（保存先ファイル名）→ 書き込みの順で
    実行し、入力が空なら保存をスキップする。ファイル名は CLI から
    取得するため関数内で `sys.argv` を直接参照する設計。
    """
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    f: io.TextIOWrapper | None = None
    try:
        f = open(filename, "r")
        content: str = f.read()
        print("---")
        print(content, end="" if content.endswith("\n") else "\n")
        print("---")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return
    finally:
        if f is not None:
            f.close()
            print(f"File '{filename}' closed.")

    print()
    print("Transform data:")
    lines: list[str] = content.splitlines()
    transformed: str = "\n".join(line + "#" for line in lines) + "\n"
    print("---")
    print(transformed, end="")
    print("---")

    new_name: str = input("Enter new file name (or empty): ")
    if new_name == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_name}'")
    out: io.TextIOWrapper | None = None
    try:
        out = open(new_name, "w")
        out.write(transformed)
        print(f"Data saved in file '{new_name}'.")
    except OSError as e:
        print(f"Error opening file '{new_name}': {e}")
        print("Data not saved.")
    finally:
        if out is not None:
            out.close()


if __name__ == "__main__":
    ft_archive_creation()
