#!/usr/bin/env python3

import sys


def get_max(inventory: dict[str, int]) -> str:
    first: bool = True
    max: str
    for i in inventory:
        if (first):
            max = i
            first = False
        else:
            if (inventory[i] > inventory[max]):
                max = i
    return (max)


def get_min(inventory: dict[str, int]) -> str:
    first: bool = True
    min: str
    for i in inventory:
        if (first):
            min = i
            first = False
        else:
            if (inventory[i] < inventory[min]):
                min = i
    return (min)


if __name__ == "__main__":
    try:
        print("=== Inventory System Analysis ===\n")
        if (len(sys.argv) < 2):
            raise Exception("No arguments provided!")
        inventory: dict[str, int] = dict()
        for i in sys.argv[1:]:
            item = (i.split(":"))
            if (len(item) != 2):
                print("Error: invalid parameter", item)
            else:
                if item[0] in inventory:
                    print("Redundant item '" + item[0] + "'. Discarding")
                else:
                    try:
                        inventory[item[0]] = int(item[1])
                    except Exception as e:
                        print("Quantity error for " + item[0] + ":", e)

        print("Got inventory:", inventory)
        print("Item list:", list(inventory.keys()))

        total: int = sum(inventory.values())
        print("Total quantity of the", len(inventory), "items:", total)

        for i in inventory:
            print("Item ", i, " represents ",
                  (round((inventory[i] / total) * 100, 1)), "%", sep="")

        max: str = get_max(inventory)
        print("Item most abundant: " + max + " with quantity", inventory[max])

        min: str = get_min(inventory)
        print("Item least abundant: " + min + " with quantity", inventory[min])

        inventory["magic_item"] = 1
        print("Inventory updated:", inventory)
    except Exception as e:
        print(e)
