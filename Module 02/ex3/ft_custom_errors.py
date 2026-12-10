#!/usr/bin/env python3

class GardenError(Exception):
    msg: str

    def __init__(self, msg: str = "Unknown garden error") -> None:
        self.msg = msg


class PlantError(GardenError):
    def __init__(self, msg: str = "Unknown plant error") -> None:
        self.msg = msg


class WaterError(GardenError):
    def __init__(self, msg: str = "Unknown water error") -> None:
        self.msg = msg


def test_plant_error() -> None:
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as e:
        print("Caught PlantError: " + e.msg)


def test_water_error() -> None:
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print("Caught WaterError: " + e.msg)


def test_garden_error(plant: bool) -> None:
    try:
        if (plant):
            raise PlantError("The tomato plant is wilting!")
        else:
            raise WaterError("Not enough water in the tank!")
    except GardenError as e:
        print("Caught GardenError: " + e.msg)


if __name__ == "__main__":
    print("Testing plant error...")
    test_plant_error()

    print("\nTesting water error...")
    test_water_error()

    print("\nTesting garden errors...")
    test_garden_error(True)
    test_garden_error(False)
    print("\nAll custom errors worked correctly!")
