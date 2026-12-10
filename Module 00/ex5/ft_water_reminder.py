#!/usr/bin/env python3

def ft_water_reminder() -> None:
    last_watered: int = int(input("Days since last watering: "))
    if (last_watered > 2):
        print("Water the plants!")
    else:
        print("Plants are fine.")
