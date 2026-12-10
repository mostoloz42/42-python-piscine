#!/usr/bin/env python3

class Plant:
    name: str
    height: float
    days: int

    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def show(self) -> None:
        print(self.name + ":", self.height, "cm,", self.days, "days old")

    def grow(self, growth: float) -> None:
        self.height = round(self.height + growth, 1)

    def age(self) -> None:
        self.days += 1


if __name__ == "__main__":
    growth: float = 0.8
    total: float = 0
    plant1: Plant = Plant("Sunflower", 30, 5)
    print("=== Garden Plant Growth ===")
    plant1.show()
    for i in range(7):
        print("=== Day", i + 1, "===")
        plant1.grow(growth)
        plant1.age()
        plant1.show()
        total += growth
    print("Growth this week:", total)
