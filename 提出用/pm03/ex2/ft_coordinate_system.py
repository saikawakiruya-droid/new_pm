#!/usr/bin/env python3
import math


def get_player_pos() -> tuple[float, float, float]:
    """`x,y,z` 形式の標準入力を受け取り 3D 座標タプルを返す。

    要素数や型が不正な場合は再入力を促す。値が float に変換できない
    ときは原因を伴うメッセージを表示して再試行する。
    """
    while True:
        raw: str = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        parts: list[str] = raw.split(",")
        if len(parts) != 3:
            print("Invalid syntax")
            continue
        try:
            values: list[float] = []
            for part in parts:
                stripped: str = part.strip()
                try:
                    values.append(float(stripped))
                except ValueError as e:
                    print(f"Error on parameter '{stripped}': {e}")
                    raise
            return (values[0], values[1], values[2])
        except ValueError:
            continue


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


def ft_coordinate_system(center: tuple[float, float, float]) -> None:
    """対話入力された 2 点と基準点の距離を表示する座標系デモ。

    `get_player_pos()` で 2 組の座標を取得し、1 組目と渡された基準点
    との距離、および 2 組の座標間の距離を `round(..., 4)` で表示する。
    基準点はテスト時に差し替え可能なよう `__main__` 側で構築して渡す。
    """
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")
    pos1: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")

    print(f"Distance to center: {round(distance(pos1, center), 4)}")

    print("\nGet a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()
    print(
        f"Distance between the 2 sets of coordinates: "
        f"{round(distance(pos1, pos2), 4)}"
    )


if __name__ == "__main__":
    origin: tuple[float, float, float] = (0.0, 0.0, 0.0)

    ft_coordinate_system(origin)
