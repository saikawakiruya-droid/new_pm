#!/usr/bin/env python3
import math


CENTER: tuple[float, float, float] = (0.0, 0.0, 0.0)


def get_player_pos() -> tuple[float, float, float]:
    """`x,y,z` 形式の標準入力を受け取り 3D 座標タプルを返す。

    `str.split` の戻り値 (list) を中間変数に保持せず、3 つの名前
    `xs, ys, zs` へタプルアンパックで受ける。要素数違反はアンパック
    時の `ValueError` で検出し、float 変換失敗は原因値 `stripped` を
    伴って報告する。戻り値は `(x, y, z)` の名前付きローカルから直接
    構築するタプルで、内部的に list を経由しない。
    """
    while True:
        raw: str = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        try:
            xs, ys, zs = raw.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        stripped: str = ""
        try:
            stripped = xs.strip()
            x: float = float(stripped)
            stripped = ys.strip()
            y: float = float(stripped)
            stripped = zs.strip()
            z: float = float(stripped)
        except ValueError as e:
            print(f"Error on parameter '{stripped}': {e}")
            continue
        return (x, y, z)


def distance(
    a: tuple[float, float, float],
    b: tuple[float, float, float],
) -> float:
    """3D 座標タプル間のユークリッド距離を返す。"""
    return math.sqrt(
        (b[0] - a[0]) ** 2
        + (b[1] - a[1]) ** 2
        + (b[2] - a[2]) ** 2
    )


def ft_coordinate_system() -> None:
    """対話入力された 2 点について原点との距離と相互距離を表示する。

    `get_player_pos()` で 2 組の座標を取得し、1 組目と原点 `CENTER` の
    距離、および 2 組の座標間の距離を `round(..., 4)` で表示する。
    原点 (0, 0, 0) は PDF が固定値として明示しているためモジュール定数
    として持ち、`__main__` には差し替え対象データを置かない。
    """
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")
    pos1: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")

    print(f"Distance to center: {round(distance(pos1, CENTER), 4)}")

    print("\nGet a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()
    print(
        f"Distance between the 2 sets of coordinates: "
        f"{round(distance(pos1, pos2), 4)}"
    )


if __name__ == "__main__":
    ft_coordinate_system()
