class GardenError(Exception):
    def __init__(self, name: str = "Unknown Garden Error") -> None:
        super().__init__(name)


class PlantError(GardenError):
    def __init__(self, name: str = "Unknown Plant Error") -> None:
        super().__init__(name)


def water_plant(plant_name: str) -> None:
    if plant_name == str.capitalize(plant_name):
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system(plant_names: list[str]) -> None:
    print("Opening watering system")

    try:
        for plant in plant_names:
            water_plant(plant)

    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return

    finally:
        print("Closing watering system\n")


if __name__ == "__main__":
    print("=== Garden Watering System ===\n")

    print("Testing valid plants...")
    test_watering_system(["Tomato", "Lettuce", "Carrots"])

    print("Testing invalid plants...")
    test_watering_system(["Tomato", "lettuce", "Carrots"])

    print("Cleanup always happens, even with errors!")
