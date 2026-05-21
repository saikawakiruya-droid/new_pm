#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._age: int = 0
        self._growth_rate: float = 0.8

        if height < 0:
            print(f"{name}: Error, height can't be negative")
        else:
            self._height = height

        if age < 0:
            print(f"{name}: Error, age can't be negative")
        else:
            self._age = age

    def show(self) -> None:
        print(
            f"{self._name}: {round(self._height, 1)}cm, "
            f"{self._age} days old"
        )

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            return False
        self._height = height
        return True

    def set_age(self, age: int) -> bool:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            return False
        self._age = age
        return True

    def grow(self) -> None:
        self._height = round(self._height + self._growth_rate, 1)

    def age(self) -> None:
        self._age += 1


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        super().__init__(name, height, age)
        self._color: str = color
        self._bloomed: bool = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._bloomed:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{round(self._height, 1)}cm long and "
            f"{round(self._trunk_diameter, 1)}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, 1)}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
    ) -> None:
        super().__init__(name, height, age)
        self._harvest_season: str = harvest_season
        self._nutritional_value: int = 0
        self._growth_rate = 2.1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1


def ft_plant_types(
    flower: Flower,
    tree: Tree,
    vegetable: Vegetable,
    vegetable_age_days: int,
) -> None:
    """`Plant` を継承した 3 つの派生クラスのデモ。

    呼び出し側から `Flower` / `Tree` / `Vegetable` の各インスタンスと、
    野菜の経過日数を受け取り、それぞれの代表的な操作
    （`bloom()` / `produce_shade()` / `grow()` & `age()`）を実行する。
    具体データ（植物名・サイズ・色・収穫期・経過日数）は関数内に
    持たず、テスト時に呼び出し側で差し替え可能。
    """
    print("=== Garden Plant Types ===")

    print("=== Flower")
    flower.show()
    print(f"[asking the {flower._name.lower()} to bloom]")
    flower.bloom()
    flower.show()
    print()

    print("=== Tree")
    tree.show()
    print(f"[asking the {tree._name.lower()} to produce shade]")
    tree.produce_shade()
    print()

    print("=== Vegetable")
    vegetable.show()
    print(
        f"[make {vegetable._name.lower()} grow and age "
        f"for {vegetable_age_days} days]"
    )
    for _ in range(vegetable_age_days):
        vegetable.grow()
        vegetable.age()
    vegetable.show()


if __name__ == "__main__":
    rose = Flower("Rose", 15.0, 10, "red")
    oak = Tree("Oak", 200.0, 365, 5.0)
    tomato = Vegetable("Tomato", 5.0, 10, "April")

    ft_plant_types(rose, oak, tomato, 20)
