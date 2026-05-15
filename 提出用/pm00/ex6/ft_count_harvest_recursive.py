def ft_count_harvest_recursive() -> None:
    days: int = int(input("Days until harvest: "))

    def count(current: int, end: int) -> None:
        if current > end:
            print("Harvest time!")
            return
        print(f"Day {current}")
        count(current + 1, end)

    count(1, days)
