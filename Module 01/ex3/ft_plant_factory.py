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
    plant1: Plant = Plant("Sunflower", 30, 15)
    print("Created:", end=" ")
    plant1.show()
    plant2: Plant = Plant("Wallflower", 50, 34)
    print("Created:", end=" ")
    plant2.show()
    plant3: Plant = Plant("Flowery", 182, 68)
    print("Created:", end=" ")
    plant3.show()
    plant4: Plant = Plant("Birch", 375, 739)
    print("Created:", end=" ")
    plant4.show()
    plant5: Plant = Plant("Exeggutor", 200, 125)
    print("Created:", end=" ")
    plant5.show()
