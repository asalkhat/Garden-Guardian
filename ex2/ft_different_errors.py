def garden_operations(operation_number: int) -> None:

    if operation_number == 0:
        int("abc")

    elif operation_number == 1:
        9 / 0

    elif operation_number == 2:
        open("/non/existent/file", "r")

    elif operation_number == 3:
        "hi" + 5

    else:
        print("Operation completed successfully\n")


def test_error_types() -> None:
    for i in range(0, 5):
        print(f"Testing operation {i}... ")
        try:
            garden_operations(i)

        except (
            ValueError,
            TypeError,
            FileNotFoundError,
            ZeroDivisionError
        ) as error:
            print(f"Caught {error.__class__.__name__}: {error}")
    print("All error types tested successfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
