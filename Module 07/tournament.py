#!/usr/bin/env python3

from ex2 import NormalStrategy, AggressiveStrategy
from ex2 import DefensiveStrategy, BattleStrategy
from ex0.Creature import Creature
import ex0
import ex1


def battle(opps: list[tuple[ex0.CreatureFactory, BattleStrategy]]) -> None:
    try:
        creature_list: list[tuple[Creature, BattleStrategy]] = list()
        for j in opps:
            creature_list.append((j[0].create_base(), j[1]))

        i: int = 0
        print("[ ", end="")
        while (i < len(opps)):
            print(f"({creature_list[i][0].name}+{opps[i][1].name})", end="")
            i += 1
            if (i < len(opps)):
                print(",", end="")
            print(" ", end="")
        print("]")
        if (len(creature_list) < 2):
            err: str = "There are not enough creatures to start a tournament"
            raise Exception(err)
        print("*** Tournament ***")
        print(f"{len(creature_list)} opponents involved")

        first: int = 0
        while first < len(creature_list):
            second: int = first + 1
            while second < len(creature_list):
                print("\n* Battle *")
                print(f"{creature_list[first][0].describe()}")
                print(" vs.")
                print(f"{creature_list[second][0].describe()}")
                print(" now fight!")
                creature_list[first][1].act(creature_list[first][0])
                creature_list[second][1].act(creature_list[second][0])
                second += 1
            first += 1
    except Exception as e:
        print("Battle error, aborting tournament:", e)


if __name__ == "__main__":
    f_fact: ex0.FlameFactory = ex0.FlameFactory()
    a_fact: ex0.AquaFactory = ex0.AquaFactory()
    t_fact: ex1.TransformCreatureFactory = ex1.TransformCreatureFactory()
    h_fact: ex1.HealingCreatureFactory = ex1.HealingCreatureFactory()
    n_strat: NormalStrategy = NormalStrategy()
    a_strat: AggressiveStrategy = AggressiveStrategy()
    d_strat: DefensiveStrategy = DefensiveStrategy()

    print("Tournament 0 (basic)")
    battle([(f_fact, n_strat), (h_fact, d_strat)])
    print("")
    print("Tournament 1 (error)")
    battle([(f_fact, a_strat), (h_fact, d_strat)])
    print("")
    print("Tournament 2 (multiple)")
    battle([(a_fact, n_strat), (h_fact, d_strat), (t_fact, a_strat)])
