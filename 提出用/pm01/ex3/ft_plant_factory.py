#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age_days: int = age
        self.growth_rate: float = 0.8

    def show(self) -> None:
        print(
            f"{self.name}: {round(self.height, 1)}cm, "
            f"{self.age_days} days old"
        )

    def grow(self) -> None:
        self.height = round(self.height + self.growth_rate, 1)

    def age(self) -> None:
        self.age_days += 1


def ft_plant_factory(plants: list[Plant]) -> None:
    """渡された `Plant` リストを `Created: <内容>` の形で順に表示する。

    植物の具体データ（name / height / age）は呼び出し側で
    `Plant(name, height, age)` として組み立てて渡す構成。
    関数本体は "Created: " プレフィックス付きで `show()` を回すだけ。
    `__init__` の引数受け取り・リスト反復の動作確認用。
    """
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()


if __name__ == "__main__":
    plants: list[Plant] = [
        Plant("Rose", 25.0, 30),
        Plant("Oak", 200.0, 365),
        Plant("Cactus", 5.0, 90),
        Plant("Sunflower", 80.0, 45),
        Plant("Fern", 15.0, 120),
    ]

    ft_plant_factory(plants)
