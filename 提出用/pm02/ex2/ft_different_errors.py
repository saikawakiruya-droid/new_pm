def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 10 / 0
    elif operation_number == 2:
        _f = open("/non/existent/file")
        _f.close()
    elif operation_number == 3:
        _ = "plant" + 5


def test_error_types(operations: list[int]) -> None:
    print("=== Garden Error Types Demo ===")
    for op in operations:
        print(f"Testing operation {op}...")
        try:
            garden_operations(op)
            print("Operation completed successfully")
        except (
            ValueError,
            ZeroDivisionError,
            FileNotFoundError,
            TypeError,
        ) as e:
            print(f"Caught {e.__class__.__name__}: {e}")
    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types([0, 1, 2, 3, 4])
