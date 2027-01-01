class GardenError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def check_plant(message: str) -> None:
    raise PlantError(message)


def check_water(message: str) -> None:
    raise WaterError(message)


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing PlantError...")
    try:
        check_plant("The Tomato Plant Is Wilting!")
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")

    print("Testing WaterError...")
    try:
        check_water("Not Enough Water In The Tank!")
    except WaterError as e:
        print(f"Caught WaterError: {e}\n")

    print("Testing catching all garden errors...")

    try:
        check_plant("The Tomato Plant Is Wilting!")
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    try:
        check_water("Not Enough Water In The Tank!")
    except GardenError as e:
        print(f"Caught GardenError: {e}\n")

    print("All custom error types work correctly!")
