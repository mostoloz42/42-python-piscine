#!/usr/bin/env python3

class Plant:
    _name: str
    _height: float
    _days: int

    def __init__(self, name: str, height: float, days: int) -> None:
        if (name == ""):
            print("Plant name cannot be empty, using default value 'Unknown'")
            name = "Unknown"
        self._name = name
        if (height < 0):
            print("Plant height cannot be negative, using default value '5'")
            height = 5
        self._height = height
        if (days < 0):
            print("Plant age cannot be negative, using default value '0'")
            days = 0
        self._days = days

    def get_name(self) -> str:
        return self._name

    def set_name(self, name: str) -> None:
        if (name == ""):
            print("New plant name cannot be empty")
        else:
            self._name = name

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if (height < 0):
            print("New plant height cannot be negative")
        else:
            self._height = height

    def get_days(self) -> int:
        return self._days

    def set_days(self, days: int) -> None:
        if (days < 0):
            print("New plant age cannot be negative")
        else:
            self._days = days

    def show(self) -> None:
        print(self._name + ":", self._height, "cm,",
              self._days, "days old")

    def grow(self, growth: float) -> None:
        self._height = round(self._height + growth, 1)

    def age(self) -> None:
        self._days += 1


if __name__ == "__main__":
    plant1: Plant = Plant("Sunflower", -4, -10)
    plant1.show()
    plant1.set_days(-7)
    plant1.set_height(-7)
    plant1.show()
