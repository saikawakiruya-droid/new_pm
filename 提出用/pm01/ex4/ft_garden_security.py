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


def ft_garden_security(
    plant: Plant,
    ok_height: float,
    ok_age: int,
    ng_height: float,
    ng_age: int,
) -> None:
    """保護属性と getter/setter による負値バリデーションのデモ。

    呼び出し側から `Plant` と、正常更新値（ok_height / ok_age）・
    拒否させる値（ng_height / ng_age）を受け取り、setter で順に
    正常更新 → 不正値拒否 → 現在状態表示の流れを実行する。
    具体データは関数内に持たず、テスト時に呼び出し側で差し替え可能。
    """
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    plant.show()
    print()

    if plant.set_height(ok_height):
        print(f"Height updated: {round(plant.get_height())}cm")
    if plant.set_age(ok_age):
        print(f"Age updated: {plant.get_age()} days")
    print()

    if not plant.set_height(ng_height):
        print("Height update rejected")
    if not plant.set_age(ng_age):
        print("Age update rejected")
    print()

    print("Current state: ", end="")
    plant.show()


if __name__ == "__main__":
    rose = Plant("Rose", 15.0, 10)

    ft_garden_security(rose, 25, 30, -5, -3)
