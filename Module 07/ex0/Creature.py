#!/usr/bin/env python3

from abc import ABC, abstractmethod


class Creature(ABC):
    name: str
    type: str

    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return (f"{self.name} is a {self.type} type monster")


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__("Flameling")
        self.type = "Fire"

    def attack(self) -> str:
        return ("Flameling used Ember!")


class Pyrodon(Creature):
    def __init__(self) -> None:
        super().__init__("Pyrodon")
        self.type = "Fire/Flying"

    def attack(self) -> str:
        return ("Pyrodon used Flamethrower!")


class Aquabub(Creature):
    def __init__(self) -> None:
        super().__init__("Aquabub")
        self.type = "Water"

    def attack(self) -> str:
        return ("Aquabub used Water Gun!")


class Torragon(Creature):
    def __init__(self) -> None:
        super().__init__("Torragon")
        self.type = "Water"

    def attack(self) -> str:
        return ("Torragon used Hydro Pump!")
