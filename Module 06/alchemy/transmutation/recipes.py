#!/usr/bin/env python3

from elements import create_fire
import alchemy


def lead_to_gold() -> str:
    str1 = f"Recipe transmuting Lead to Gold: brew '{alchemy.create_air()}'"
    str2 = f" and '{alchemy.strength_potion()}' mixed with '{create_fire()}'"
    return (str1 + str2)
