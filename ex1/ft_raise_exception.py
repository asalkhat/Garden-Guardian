def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp = int(temp_str)

    if temp >= 0 and temp <= 40:
        print(f"Temperature is now {temp}°C\n")
        return temp
    elif temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    else:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")


def test_temperature(temp_str: str) -> None:
    try:
        temp = input_temperature(temp_str)
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    test_temperature("25")
    test_temperature("abc")
    test_temperature("100")
    test_temperature("-50")
    print("All tests completed - program didn't crash!")
