#!/usr/bin/env python3

from ex0 import CreatureFactory
from ex0.Creature import Creature
from .Creature import Sproutling, Bloomelle, Shiftling, Morphagon


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return (Sproutling())

    def create_evolved(self) -> Creature:
        return (Bloomelle())


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return (Shiftling())

    def create_evolved(self) -> Creature:
        return (Morphagon())
