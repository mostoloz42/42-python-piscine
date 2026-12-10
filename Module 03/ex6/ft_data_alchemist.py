#!/usr/bin/env python3

import random


def get_median(score_dict: dict[str, int]) -> float:
    sum: int = 0
    for value in score_dict:
        sum += score_dict[value]
    return round(sum / len(score_dict), 2)


if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    init_list: list[str] = ["Alice", "bob", "Charlie", "dylan",
                            "Emma", "Gregory", "sara", "kevin", "Liam"]

    print("Initial list of players:", init_list)
    all_cap: list[str] = [value.capitalize() for value in init_list]
    print("New list with every name capitalized:", all_cap)
    init_cap: list[str] = [value for value in init_list
                           if value.capitalize() == value]
    print("New list with only the already capitalized names", init_cap)

    score_dict: dict[str, int] = {value: random.randrange(0, 1000)
                                  for value in all_cap}
    print("Score dict:", score_dict)
    median: float = get_median(score_dict)
    print("Score average is", median)
    highscore_dict: dict[str, int] = {value: score_dict[value]
                                      for value in score_dict
                                      if score_dict[value] > median}
    print("High scores:", highscore_dict)
