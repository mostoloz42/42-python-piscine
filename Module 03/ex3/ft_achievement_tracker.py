#!/usr/bin/env python3

import random


class Player:
    name: str
    achievements: set[str]

    def __init__(self, name: str, achievements: set[str]):
        self.name = name
        self.achievements = achievements

    def print_data(self) -> None:
        print("Player " + self.name + ":", self.achievements)


def gen_player_achievements(achievements: list[str]) -> set[str]:
    achievement_nmb: int = random.randrange(5, len(achievements))
    achievement_set: set[str] = set()
    i: int = 0
    while (i < achievement_nmb):
        achievement_set.add(random.choice(achievements))
        i += 1
    return (achievement_set)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    achievements: list[str] = ['Crafting Genius', 'World Savior',
                               'Master Explorer', 'Collector Supreme',
                               'Untouchable', 'Boss Slayer',
                               'Strategist', 'Speed Runner', 'Survivor',
                               'Treasure Hunter', 'Unstoppable',
                               'Hidden Path Finder', 'First Steps',
                               'Sharp Mind']

    player1: Player = Player("Alice", gen_player_achievements(achievements))
    player1.print_data()
    player2: Player = Player("Bob", gen_player_achievements(achievements))
    player2.print_data()
    player3: Player = Player("Charlie", gen_player_achievements(achievements))
    player3.print_data()
    player4: Player = Player("Dylan", gen_player_achievements(achievements))
    player4.print_data()

    print("\nAll distint achievements:", set(achievements))

    print("\nCommon achievements:", set.intersection(player1.achievements,
                                                     player2.achievements,
                                                     player3.achievements,
                                                     player4.achievements))

    print("\nOnly " + player1.name + " has:",
          player1.achievements.difference(player2.achievements,
                                          player3.achievements,
                                          player4.achievements))
    print("Only " + player2.name + " has:",
          player2.achievements.difference(player1.achievements,
                                          player3.achievements,
                                          player4.achievements))
    print("Only " + player3.name + " has:",
          player3.achievements.difference(player2.achievements,
                                          player1.achievements,
                                          player4.achievements))
    print("Only " + player4.name + " has:",
          player4.achievements.difference(player2.achievements,
                                          player3.achievements,
                                          player1.achievements))

    print("\n" + player1.name + " is missing:",
          set(achievements).difference(player1.achievements))
    print(player2.name + " is missing:",
          set(achievements).difference(player2.achievements))
    print(player3.name + " is missing:",
          set(achievements).difference(player3.achievements))
    print(player4.name + " is missing:",
          set(achievements).difference(player4.achievements))
