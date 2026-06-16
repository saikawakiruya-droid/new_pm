#!/usr/bin/env python3
import typing


def secure_archive(
    filename: str,
    action: str = "read",
    content: str = "",
) -> tuple[bool, str]:
    """ファイル I/O を `with` で安全に行い `(成否, 結果文字列)` を返す。

    `action="read"` で内容を読み、`action="write"` で `content` を書き込み
    成功メッセージを返す。失敗時は例外を捕捉し `(False, エラーメッセージ)`
    にラップして返す。
    """
    f: typing.IO[str]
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


def ft_vault_security(
    nonexistent_file: str,
    inaccessible_file: str,
    regular_file: str,
    output_file: str,
    fallback_content: str,
) -> None:
    """`secure_archive()` の各ケースを順に呼んで結果タプルを表示する。

    存在しないファイル・アクセス不可ファイル・通常ファイルの読み込みを
    試した上で、読み込み成功時はその内容を、失敗時は `fallback_content`
    を書き込みに使う。各パスはテスト時に差し替え可能なよう `__main__`
    側で構築して渡す。
    """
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
    nonexistent_file: str = "/not/existing/file"
    inaccessible_file: str = "/etc/master.passwd"
    regular_file: str = "ancient_fragment.txt"
    output_file: str = "new_archive.txt"
    fallback_content: str = "sample content"

    ft_vault_security(
        nonexistent_file,
        inaccessible_file,
        regular_file,
        output_file,
        fallback_content,
    )
