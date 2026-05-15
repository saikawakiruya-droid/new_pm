import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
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
    try:
        out: typing.IO = open(new_name, "w")
    except OSError as e:
        print(f"Error opening file '{new_name}': {e}")
        print("Data not saved.")
        return

    try:
        out.write(transformed)
        print(f"Data saved in file '{new_name}'.")
    finally:
        out.close()


if __name__ == "__main__":
    main()
