#!/usr/bin/env python3


def ft_garden_intro(name: str, height: int, age: int) -> None:
    """庭の最初の植物情報（名前・高さ・年齢）を表示するイントロ。

    変数・型ヒント・f-string の基礎を確認するための関数。
    植物の具体データ（name / height / age）は呼び出し側で渡し、
    関数本体はフォーマット出力のみ担当する。
    """
    print("=== Welcome to My Garden ===")
    print(f"Plant: {name}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print()
    print("=== End of Program ===")


if __name__ == "__main__":
    name: str = "Rose"
    height: int = 25
    age: int = 30

    ft_garden_intro(name, height, age)
