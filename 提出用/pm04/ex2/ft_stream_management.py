import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        sys.stdout.write("Usage: ft_stream_management.py <file>\n")
        return

    filename: str = sys.argv[1]
    sys.stdout.write("=== Cyber Archives Recovery & Preservation ===\n")
    sys.stdout.write(f"Accessing file '{filename}'\n")

    try:
        f: typing.IO = open(filename, "r")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        return

    try:
        content: str = f.read()
        sys.stdout.write("---\n")
        sys.stdout.write(content)
        if not content.endswith("\n"):
            sys.stdout.write("\n")
        sys.stdout.write("---\n")
    finally:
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
    try:
        out: typing.IO = open(new_name, "w")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{new_name}': {e}\n")
        sys.stdout.write("Data not saved.\n")
        return

    try:
        out.write(transformed)
        sys.stdout.write(f"Data saved in file '{new_name}'.\n")
    finally:
        out.close()


if __name__ == "__main__":
    main()
