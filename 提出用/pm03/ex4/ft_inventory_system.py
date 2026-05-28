#!/usr/bin/env python3
import sys


def add_item(inventory: dict[str, int], arg: str) -> None:
    colon: int = -1
    i: int = 0
    while i < len(arg):
        if arg[i] == ":":
            colon = i
            break
        i += 1
    if colon < 0:
        print(f"Error - invalid parameter '{arg}'")
        return
    name: str = arg[:colon]
    quantity_str: str = arg[colon + 1:]
    if not name or not quantity_str:
        print(f"Error - invalid parameter '{arg}'")
        return
    if name in inventory:
        print(f"Redundant item '{name}' - discarding")
        return
    try:
        quantity: int = int(quantity_str)
    except ValueError as e:
        print(f"Quantity error for '{name}': {e}")
        return
    inventory[name] = quantity


def ft_inventory_system() -> None:
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        add_item(inventory, arg)
    print(f"Got inventory: {inventory}")

    if not inventory:
        print("Error - inventory is empty")
        print(
            f"Usage: python3 {sys.argv[0]} "
            "<item_name>:<quantity> [<item_name>:<quantity> ...]"
        )
        print(
            f"Example: python3 {sys.argv[0]} "
            "sword:1 potion:5 shield:2"
        )
        return

    items: list[str] = list(inventory.keys())
    print(f"Item list: {items}")

    total: int = sum(inventory.values())
    n: int = len(items)
    print(f"Total quantity of the {n} items: {total}")

    raws: list[float] = [inventory[name] / total * 1000 for name in items]
    floors: list[int] = [int(r) for r in raws]
    remainders: list[float] = [r - int(r) for r in raws]

    deficit: int = 1000 - sum(floors)
    given: int = 0
    while given < deficit:
        best_idx: int = 0
        best_rem: float = remainders[0]
        j: int = 1
        while j < n:
            if remainders[j] > best_rem:
                best_rem = remainders[j]
                best_idx = j
            j += 1
        floors[best_idx] += 1
        remainders[best_idx] = -1.0
        given += 1

    i: int = 0
    while i < n:
        percent: float = floors[i] / 10
        print(f"Item {items[i]} represents {percent}%")
        i += 1

    max_value: int = max(inventory.values())
    min_value: int = min(inventory.values())
    most: str = ""
    least: str = ""
    for name in inventory.keys():
        if not most and inventory[name] == max_value:
            most = name
        if not least and inventory[name] == min_value:
            least = name
    print(f"Item most abundant: {most} with quantity {max_value}")
    print(f"Item least abundant: {least} with quantity {min_value}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()
