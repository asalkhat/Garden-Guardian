#!/usr/bin/env python3


class GardenError(Exception):
    def __init__(self, name: str = "Unknown Garden Error") -> None:
        super().__init__(name)


class PlantError(GardenError):
    def __init__(self, name: str = "Unknown Plant Error") -> None:
        super().__init__(name)


class WaterError(GardenError):
    def __init__(self, name: str = "Unknown Water Error") -> None:
        super().__init__(name)


def test_error(error_type: str) -> None:
    if error_type == "plant":
        raise PlantError("The Tomato Plant Is Wilting!")

    elif error_type == "water":
        raise WaterError("Not Enough Water In The Tank!")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing PlantError...")

    try:
        test_error("plant")
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")

    print("Testing WaterError...")

    try:
        test_error("water")
    except WaterError as e:
        print(f"Caught WaterError: {e}\n")

    print("Testing catching all garden errors...")

    try:
        test_error("plant")
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    try:
        test_error("water")
    except GardenError as e:
        print(f"Caught GardenError: {e}\n")

    print("All custom error types work correctly!")
