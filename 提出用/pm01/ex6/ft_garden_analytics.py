#!/usr/bin/env python3
from typing import Any


class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_count: int = 0
            self._age_count: int = 0
            self._show_count: int = 0

        def increment_grow(self) -> None:
            self._grow_count += 1

        def increment_age(self) -> None:
            self._age_count += 1

        def increment_show(self) -> None:
            self._show_count += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, "
                f"{self._show_count} show"
            )

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._age: int = 0
        self._growth_rate: float = 0.8
        self._stats: Plant._Stats = Plant._Stats()

        if height < 0:
            print(f"{name}: Error, height can't be negative")
        else:
            self._height = height

        if age < 0:
            print(f"{name}: Error, age can't be negative")
        else:
            self._age = age

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def show(self) -> None:
        self._stats.increment_show()
        print(
            f"{self._name}: {round(self._height, 1)}cm, "
            f"{self._age} days old"
        )

    def display_stats(self) -> None:
        self._stats.display()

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
        self._stats.increment_grow()
        self._height = round(self._height + self._growth_rate, 1)

    def age(self) -> None:
        self._stats.increment_age()
        self._age += 1


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        super().__init__(name, height, age)
        self._color: str = color
        self._bloomed: bool = False
        self._growth_rate = 8.0

    def bloom(self) -> None:
        self._bloomed = True

    def is_bloomed(self) -> bool:
        return self._bloomed

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._bloomed:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_count: int = 0

        def increment_shade(self) -> None:
            self._shade_count += 1

        def display(self) -> None:
            super().display()
            print(f" {self._shade_count} shade")

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = trunk_diameter
        self._stats = Tree._TreeStats()

    def produce_shade(self) -> None:
        if isinstance(self._stats, Tree._TreeStats):
            self._stats.increment_shade()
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


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        seeds: int = 0,
    ) -> None:
        super().__init__(name, height, age, color)
        self._seeds: int = seeds
        self._growth_rate = 30.0
        self._age_step: int = 20

    def set_seeds(self, count: int) -> None:
        self._seeds = count

    def age(self) -> None:
        self._stats.increment_age()
        self._age += self._age_step

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seeds}")


def display_plant_stats(plant: Any) -> None:
    print(f"[statistics for {plant._name}]")
    plant.display_stats()


def ft_garden_analytics(
    young_age: int,
    old_age: int,
    flower: Flower,
    tree: Tree,
    seed: Seed,
    seed_count: int,
) -> None:
    """庭の統計機能（`@staticmethod` / `@classmethod` / ネストクラス）のデモ。

    呼び出し側から年齢チェック用の 2 値、`Flower` / `Tree` / `Seed` の
    各インスタンス、Seed に設定する種数を受け取り、それぞれの代表的な
    操作を実行する。最後に `Plant.anonymous()` で匿名生成も確認する。
    具体データは関数内に持たず、テスト時に呼び出し側で差し替え可能。
    """
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(
        f"Is {young_age} days more than a year? -> "
        f"{Plant.is_older_than_year(young_age)}"
    )
    print(
        f"Is {old_age} days more than a year? -> "
        f"{Plant.is_older_than_year(old_age)}"
    )
    print()

    print("=== Flower")
    flower.show()
    display_plant_stats(flower)
    print(f"[asking the {flower._name.lower()} to grow and bloom]")
    flower.grow()
    flower.bloom()
    flower.show()
    display_plant_stats(flower)
    print()

    print("=== Tree")
    tree.show()
    display_plant_stats(tree)
    print(f"[asking the {tree._name.lower()} to produce shade]")
    tree.produce_shade()
    display_plant_stats(tree)
    print()

    print("=== Seed")
    seed.show()
    print(f"[make {seed._name.lower()} grow, age and bloom]")
    seed.grow()
    seed.age()
    seed.bloom()
    seed.set_seeds(seed_count)
    seed.show()
    display_plant_stats(seed)
    print()

    print("=== Anonymous")
    unknown = Plant.anonymous()
    unknown.show()
    display_plant_stats(unknown)


if __name__ == "__main__":
    rose = Flower("Rose", 15.0, 10, "red")
    oak = Tree("Oak", 200.0, 365, 5.0)
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")

    ft_garden_analytics(30, 400, rose, oak, sunflower, 42)
