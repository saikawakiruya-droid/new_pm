def secure_archive(
    filename: str,
    action: str = "read",
    content: str = "",
) -> tuple[bool, str]:
    try:
        if action == "read":
            with open(filename, "r") as f:
                return (True, f.read())
        elif action == "write":
            with open(filename, "w") as f:
                f.write(content)
            return (True, "Content successfully written to file")
        else:
            return (False, f"Unknown action '{action}'")
    except OSError as e:
        return (False, str(e))


def main(
    nonexistent_file: str,
    inaccessible_file: str,
    regular_file: str,
    output_file: str,
    fallback_content: str,
) -> None:
    print("=== Cyber Archives Security ===")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive(nonexistent_file))
    print()

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive(inaccessible_file))
    print()

    print("Using 'secure_archive' to read from a regular file:")
    result: tuple[bool, str] = secure_archive(regular_file)
    print(result)
    print()

    print("Using 'secure_archive' to write previous content to a new file:")
    if result[0]:
        print(
            secure_archive(
                output_file, action="write", content=result[1]
            )
        )
    else:
        print(
            secure_archive(
                output_file, action="write", content=fallback_content
            )
        )


if __name__ == "__main__":
    main(
        nonexistent_file="/not/existing/file",
        inaccessible_file="/etc/master.passwd",
        regular_file="ancient_fragment.txt",
        output_file="new_archive.txt",
        fallback_content="sample content",
    )
