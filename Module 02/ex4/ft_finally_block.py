#!/usr/bin/env python3

class PlantError(Exception):
    msg: str

    def __init__(self, msg: str = "Unknown plant error") -> None:
        self.msg = msg


def water_plant(plant_name: str) -> None:
    if (plant_name.capitalize() == plant_name):
        print("Watering " + plant_name + ": [OK]")
    else:
        raise PlantError("Invalid plant name to water: '" + plant_name + "'")


def test_watering_system(valid: bool) -> None:
    try:
        print("Opening watering system")
        if (valid):
            water_plant("Tomato")
            water_plant("Lettuce")
            water_plant("Carrots")
        else:
            water_plant("Tomato")
            water_plant("lettuce")
    except PlantError as e:
        print("Caught", e.__class__.__name__, ": " + e.msg)
        print("... ending tests and returning to main")
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    print("Testing valid plants...")
    test_watering_system(True)

    print("\nTesting invalid plants...")
    test_watering_system(False)

    print("\nAll custom errors worked correctly!")
