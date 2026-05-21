#!/usr/bin/env python3


class Plant:
    def __init__(self) -> None:
        self.name: str = ""
        self.height: float = 0.0
        self.age_days: int = 0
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


def ft_plant_growth(plant: Plant) -> None:
    """渡された `Plant` の 1 週間分の成長シミュレーションを表示する。

    呼び出し側で生成・初期化済みの `Plant` を受け取り、初期高さを
    記録した上で 7 日間ループで `grow()` / `age()` を呼び出して
    状態を更新・表示する。最後に「今週の成長量」をまとめて出力する。
    植物の名前や数値などの具体データは関数内に持たせず、`__main__`
    側で組み立てて渡す構成。
    """
    print("=== Garden Plant Growth ===")

    initial_height: float = plant.height
    plant.show()

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        plant.grow()
        plant.age()
        plant.show()

    growth: float = round(plant.height - initial_height, 1)
    print(f"Growth this week: {growth}cm")


if __name__ == "__main__":
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.age_days = 30
    rose.growth_rate = 0.8

    ft_plant_growth(rose)
