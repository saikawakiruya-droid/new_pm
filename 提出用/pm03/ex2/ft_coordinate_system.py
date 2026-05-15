import math


def get_player_pos() -> tuple[float, float, float]:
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
    return math.sqrt(
        (b[0] - a[0]) ** 2
        + (b[1] - a[1]) ** 2
        + (b[2] - a[2]) ** 2
    )


def main() -> None:
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")
    pos1: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")

    center: tuple[float, float, float] = (0.0, 0.0, 0.0)
    print(f"Distance to center: {round(distance(pos1, center), 4)}")

    print("\nGet a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()
    print(
        f"Distance between the 2 sets of coordinates: "
        f"{round(distance(pos1, pos2), 4)}"
    )


if __name__ == "__main__":
    main()
