#!/usr/bin/env python3

class Plant:
    class Stats:
        _grow_num: int
        _show_num: int
        _age_num: int

        def __init__(self) -> None:
            self._grow_num = 0
            self._show_num = 0
            self._age_num = 0

        def show(self) -> None:
            print("Stats:", self._grow_num, "grow,",
                  self._show_num, "show,", self._age_num, "age")

        def call_grow(self) -> None:
            self._grow_num += 1

        def call_show(self) -> None:
            self._show_num += 1

        def call_age(self) -> None:
            self._age_num += 1

    _name: str
    _height: float
    _days: int
    stats: Stats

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
        self.stats = self.Stats()

    @staticmethod
    def check_year(time: int) -> bool:
        return (time > 365)

    @classmethod
    def create_empty(cls) -> "Plant":
        return Plant("Unknown", 0.0, 0)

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
        self.stats.call_show()

    def grow(self, growth: float) -> None:
        self._height = round(self._height + growth, 1)
        self.stats.call_grow()

    def age(self) -> None:
        self._days += 1
        self.stats.call_age()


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
            print(" " + self._name + " has not bloomed yet")
        else:
            print(" " + self._name + " is blooming beautifully!")

    def bloom(self) -> None:
        self.bloomed = True


class Seed(Flower):
    seed_num: int

    def __init__(self, name: str, height: float, days: int, color: str):
        super().__init__(name, height, days, color)
        self.seed_num = 0

    def show(self) -> None:
        super().show()
        print(" Seed number:", self.seed_num)

    def bloom(self) -> None:
        super().bloom()
        self.seed_num += 17


class Tree(Plant):
    class tree_stats(Plant.Stats):
        _shade_num: int

        def __init__(self) -> None:
            super().__init__()
            self._shade_num = 0

        def show(self) -> None:
            super().show()
            print("", self._shade_num, "shade")

        def call_shade(self) -> None:
            self._shade_num += 1

    trunk_diameter: float
    stats: tree_stats

    def __init__(self, name: str, height: float, days: int, diameter: float):
        super().__init__(name, height, days)
        self.trunk_diameter = diameter
        self.stats = self.tree_stats()

    def show(self) -> None:
        super().show()
        print(" Trunk diameter:", self.trunk_diameter, "cm")

    def produce_shade(self) -> None:
        print(self._name + " now casts a shade of", self._height, "cm" +
              " long and", self.trunk_diameter, "cm wide")
        self.stats.call_shade()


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


def print_stats(plant: Plant | Tree) -> None:
    print("[ Printing stats of " + plant._name + " ]")
    plant.stats.show()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("\n=== Checking year ===")
    print("Checking 400 days... ->", Plant.check_year(400))
    print("Checking 5 days... ->", Plant.check_year(5))

    print("\n=== Checking Flower ===")
    flower1: Flower = Flower("Sunflower", 40, 20, "yellow")
    flower1.show()
    print_stats(flower1)
    print("[ Growing and Blooming the " + flower1.get_name() + " ]")
    flower1.bloom()
    flower1.grow(5)
    flower1.show()
    print_stats(flower1)

    print("\n=== Checking Tree ===")
    tree1: Tree = Tree("Oak", 5234, 600, 80)
    tree1.show()
    print_stats(tree1)
    print("[ Producing the " + tree1.get_name() + "'s shade... ]")
    tree1.produce_shade()
    print_stats(tree1)

    print("\n=== Checking Seed ===")
    seed1: Seed = Seed("Rose", 20, 40, "yellow")
    seed1.show()
    print("[ Growing, Blooming and Aging the " + seed1.get_name() + " ]")
    seed1.bloom()
    seed1.grow(8)
    seed1.age()
    seed1.show()
    print_stats(seed1)

    print("\n=== Creating empty plant ===")
    empty_plant = Plant.create_empty()
    empty_plant.show()
    print_stats(empty_plant)
