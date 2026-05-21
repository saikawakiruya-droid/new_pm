#!/usr/bin/env python3


class Plant:
    def __init__(self) -> None:
        self.name: str = ""
        self.height: int = 0
        self.age: int = 0

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def ft_garden_data(plants: list[Plant]) -> None:
    """渡された `Plant` のリストを順番に表示するデモ。

    植物の具体データ（name / height / age）は呼び出し側で
    `Plant()` を生成して設定し、リストに詰めて渡す構成。
    関数本体は受け取ったリストを `show()` で順に表示するだけ。
    クラス・インスタンス属性・メソッド呼び出しの基礎確認用。
    """
    print("=== Garden Plant Registry ===")
    for plant in plants:
        plant.show()


if __name__ == "__main__":
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.age = 30

    sunflower = Plant()
    sunflower.name = "Sunflower"
    sunflower.height = 80
    sunflower.age = 45

    cactus = Plant()
    cactus.name = "Cactus"
    cactus.height = 15
    cactus.age = 120

    ft_garden_data([rose, sunflower, cactus])
