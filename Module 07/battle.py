#!/usr/bin/env python3
import ex0
from ex0.Creature import Creature


def test_factories(factory: ex0.CreatureFactory) -> None:
    print("Testing Factory:")
    base_creature: Creature = factory.create_base()
    print(base_creature.describe())
    print(base_creature.attack())
    evol_creature: Creature = factory.create_evolved()
    print(evol_creature.describe())
    print(evol_creature.attack())


def battle(fact_1: ex0.CreatureFactory, fact_2: ex0.CreatureFactory) -> None:
    print("Testing battle")
    base_1: Creature = fact_1.create_base()
    base_2: Creature = fact_2.create_base()
    print(base_1.describe())
    print(" vs.")
    print(base_2.describe())
    print(" fight!")
    print(base_1.attack())
    print(base_2.attack())


if __name__ == "__main__":
    test_factories(ex0.FlameFactory())
    print("")
    test_factories(ex0.AquaFactory())
    print("")
    battle(ex0.FlameFactory(), ex0.AquaFactory())
