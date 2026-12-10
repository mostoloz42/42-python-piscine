#!/usr/bin/env python3

import math


def get_list_length(lst: list[str]) -> int:
    count: int = 0
    for i in lst:
        count += 1
    return (count)


def get_player_pos() -> tuple[float, ...]:
    valid: bool = False
    msg: str = "Enter new coordinates as floats in format 'x, y, z': "
    while (not valid):
        valid = True
        try:
            input_list: list[str] = input(msg).split(", ")
            lst_len: int = get_list_length(input_list)
            if (lst_len != 3):
                raise Exception
            coords: tuple[float, ...] = tuple([float(i) for i in input_list])
        except Exception:
            print("Invalid syntax")
            valid = False
    return (coords)


def get_distance(p1: tuple[float, ...], p2: tuple[float, ...]) -> float:
    sqrt = (p2[0] - p1[0])**2 + (p2[1] - p1[1])**2 + (p2[2] - p1[2])**2
    result = math.sqrt(sqrt)
    return (round(result, 4))


if __name__ == "__main__":
    try:
        print("=== Game Coordinate System ===\n")
        print("Get a first set of coordinates")
        coords1: tuple[float, ...] = get_player_pos()
        print("Got first tuple:", coords1)
        print("It includes: X= ", coords1[0], ", Y= ",
              coords1[1], ", Z= ", coords1[2], sep="")
        print("Distance to center is: ", get_distance(coords1, (0, 0, 0)))

        print("Get a second set of coordinates")
        coords2: tuple[float, ...] = get_player_pos()
        print("Distance between both sets is: ",
              get_distance(coords1, coords2))
    except KeyboardInterrupt:
        print("\nKeyboard interruption detected, shutting down...")
    except Exception as e:
        print("An unexpected exception has ocurred:", e)
