#!/usr/bin/env python3
import sys


def add_item(inventory: dict[str, int], arg: str) -> None:
    """`<name>:<quantity>` 形式の 1 引数をパースして inventory に追加する。

    形式違反・重複・整数化失敗はメッセージ付きで破棄し inventory は
    変更しない。重複時は先に追加されたもの (CLI 出現順) を優先。
    inventory は破壊的に更新される。
    """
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
    """空 dict から開始し CLI 引数のアイテムを順次追加して集計表示する。

    PDF ヒント "At the beginning of the game, your inventory is usually
    empty" に従い `inventory: dict[str, int] = {}` を起点に、
    `sys.argv[1:]` の各要素を `add_item()` で 1 つずつ追加していく。
    得られた dict に対してアイテム一覧・合計数・各アイテムの割合・
    最多/最少アイテム・追加更新後の状態を出力する。割合は per-item
    `round(..., 1)` ではなく Largest Remainder Method (Hare quota) で
    算出し、合計が必ず 100.0% になるよう端数 0.1% を「余り (raw -
    floor) が大きい順」で分配する。同点時は CLI 出現順で先勝ち
    （手動 `>` 比較ループで自動的にそうなる）。アイテム入力は CLI
    から取得するため関数内で `sys.argv` を直接参照する設計。
    """
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        add_item(inventory, arg)
    print(f"Got inventory: {inventory}")

    if not inventory:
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
