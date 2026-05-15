import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        if ":" not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue
        name, _, quantity_str = arg.partition(":")
        if not name or not quantity_str:
            print(f"Error - invalid parameter '{arg}'")
            continue
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            quantity: int = int(quantity_str)
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue
        inventory[name] = quantity
    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = parse_inventory(sys.argv[1:])
    print(f"Got inventory: {inventory}")

    if not inventory:
        return

    items: list[str] = list(inventory.keys())
    print(f"Item list: {items}")

    total: int = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")

    for name, quantity in inventory.items():
        percent: float = round(quantity / total * 100, 1)
        print(f"Item {name} represents {percent}%")

    max_value: int = max(inventory.values())
    min_value: int = min(inventory.values())
    most: str = next(
        name for name, q in inventory.items() if q == max_value
    )
    least: str = next(
        name for name, q in inventory.items() if q == min_value
    )
    print(f"Item most abundant: {most} with quantity {max_value}")
    print(f"Item least abundant: {least} with quantity {min_value}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
