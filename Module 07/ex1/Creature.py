#!/usr/bin/env python3

from ex0.Creature import Creature
from .Capability import HealCapability, TransformCapability


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Sproutling")
        self.type = "Grass"

    def attack(self) -> str:
        return ("Sproutling used Absorb!")

    def heal(self) -> str:
        return ("Sproutling healed itself for a small amount")


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Bloomelle")
        self.type = "Grass/Fairy"

    def attack(self) -> str:
        return ("Bloomelle used Giga Drain!")

    def heal(self) -> str:
        return ("Bloomelle heals itself and others for a large amount")


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Shiftling")
        self.type = "Normal"

    def attack(self) -> str:
        if (self.transformed):
            return ("Shiftling performs a boosted strike!")
        else:
            return ("Shiftling attacks normally.")

    def transform(self) -> str:
        if (not self.transformed):
            self.transformed = True
            return ("Shiftling shifts into a sharper form!")
        else:
            return ("Error: Shiftling is already transformed!")

    def revert(self) -> str:
        if (self.transformed):
            self.transformed = False
            return ("Shiftling returns to normal.")
        else:
            return ("Error: Shiftling is already in its normal form!")


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Morphagon")
        self.type = "Normal/Dragon"

    def attack(self) -> str:
        if (self.transformed):
            return ("Morphagon unleashes a devastating morph strike!")
        else:
            return ("Morphagon attacks normally.")

    def transform(self) -> str:
        if (not self.transformed):
            self.transformed = True
            return ("Morphagon morphs into a draconic battle form!")
        else:
            return ("Error: Morphagon is already transformed!")

    def revert(self) -> str:
        if (self.transformed):
            self.transformed = False
            return ("Morphagon stabilizes its form.")
        else:
            return ("Error: Morphagon is already in its normal form!")
