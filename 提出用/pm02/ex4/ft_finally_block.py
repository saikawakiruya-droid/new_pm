class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system(plants: list[str]) -> None:
    try:
        print("Opening watering system")
        for plant in plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")


def main(valid_plants: list[str], invalid_plants: list[str]) -> None:
    print("=== Garden Watering System ===")

    print("\nTesting valid plants...")
    test_watering_system(valid_plants)

    print("\nTesting invalid plants...")
    test_watering_system(invalid_plants)

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    main(
        ["Tomato", "Lettuce", "Carrots"],
        ["Tomato", "lettuce", "Carrots"],
    )
