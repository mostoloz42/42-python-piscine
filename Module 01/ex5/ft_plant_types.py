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


class Flower(Plant):
    color: str
    bloomed: bool

    def __init__(self, name: str, height: float, days: int, color: str):
        super().__init__(name, height, days)
        self.color = color
        self.bloomed = False

    def show(self) -> None:
        super().show()
        print(" Color: " + self.color)
        if (not self.bloomed):
            print(self._name + " has not bloomed yet")
        else:
            print(self._name + " is blooming beautifully!")

    def bloom(self) -> None:
        self.bloomed = True


class Tree(Plant):
    trunk_diameter: float

    def __init__(self, name: str, height: float, days: int, diameter: float):
        super().__init__(name, height, days)
        self.trunk_diameter = diameter

    def show(self) -> None:
        super().show()
        print(" Trunk diameter:", self.trunk_diameter, "cm")

    def produce_shade(self) -> None:
        print(self._name + " now casts a shade of", self._height, "cm" +
              " long and", self.trunk_diameter, "cm wide")


class Vegetable(Plant):
    harvest_season: str
    nutritional_value: float

    def __init__(self, name: str, height: float, days: int,
                 season: str, nutrition: float):
        super().__init__(name, height, days)
        self.harvest_season = season
        self.nutritional_value = nutrition

    def show(self) -> None:
        super().show()
        print(" Harvest season: " + self.harvest_season)
        print(" Nutritional value:", self.nutritional_value)

    def grow(self, growth: float) -> None:
        super().grow(growth)
        self.nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self.nutritional_value += 0.5


if __name__ == "__main__":
    flower1: Flower = Flower("Sunflower", 30, 5, "yellow")
    flower1.show()
    print("=== (Blooming the " + flower1.get_name() + "...) ===")
    flower1.bloom()
    flower1.show()
    print("")
    tree1: Tree = Tree("Oak", 5234, 600, 80)
    tree1.show()
    print("=== (Producing the " + tree1.get_name() + "'s shade...) ===")
    tree1.produce_shade()
    print("")
    vegetable1: Vegetable = Vegetable("Cucumber", 20, 1, "May", 0)
    vegetable1.show()
    print("=== (Growing and aging the " + vegetable1.get_name() + "...) ===")
    for i in range(20):
        vegetable1.grow(1)
        vegetable1.age()
    vegetable1.show()
