def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp = int(temp_str)
    print(f"Temperature is now {temp}°C")
    return temp


def test_temperature(temp_str: str) -> None:
    try:
        temp = input_temperature(temp_str)
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    test_temperature("25")
    test_temperature("abc")
    print("All tests completed - program didn't crash!")
