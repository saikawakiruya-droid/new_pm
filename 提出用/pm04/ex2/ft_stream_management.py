#!/usr/bin/env python3
import io
import sys


def ft_stream_management() -> None:
    """`input()` を使わず標準ストリーム経由で ex1 と同じ処理を行う。

    通常出力は `sys.stdout`、エラーは `[STDERR]` プレフィックス付きで
    `sys.stderr`、対話入力は `sys.stdin.readline()` から取得する。
    ファイル名は CLI から取得するため関数内で `sys.argv` を直接参照
    する設計。
    """
    if len(sys.argv) != 2:
        sys.stdout.write("Usage: ft_stream_management.py <file>\n")
        return

    filename: str = sys.argv[1]
    sys.stdout.write("=== Cyber Archives Recovery & Preservation ===\n")
    sys.stdout.write(f"Accessing file '{filename}'\n")

    f: io.TextIOWrapper | None = None
    try:
        f = open(filename, "r")
        content: str = f.read()
        sys.stdout.write("---\n")
        sys.stdout.write(content)
        if not content.endswith("\n"):
            sys.stdout.write("\n")
        sys.stdout.write("---\n")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        return
    finally:
        if f is not None:
            f.close()
            sys.stdout.write(f"File '{filename}' closed.\n")

    sys.stdout.write("\nTransform data:\n")
    lines: list[str] = content.splitlines()
    transformed: str = "\n".join(line + "#" for line in lines) + "\n"
    sys.stdout.write("---\n")
    sys.stdout.write(transformed)
    sys.stdout.write("---\n")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_name: str = sys.stdin.readline().rstrip("\n")

    if new_name == "":
        sys.stdout.write("Not saving data.\n")
        return

    sys.stdout.write(f"Saving data to '{new_name}'\n")
    out: io.TextIOWrapper | None = None
    try:
        out = open(new_name, "w")
        out.write(transformed)
        sys.stdout.write(f"Data saved in file '{new_name}'.\n")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{new_name}': {e}\n")
        sys.stdout.write("Data not saved.\n")
    finally:
        if out is not None:
            out.close()


if __name__ == "__main__":
    ft_stream_management()
