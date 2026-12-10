#!/usr/bin/env python3

def ft_harvest_total() -> None:
    total: int = 0
    i: int = 0
    while (i < 3):
        total += int(input(f"Day {(i + 1)} of harvest: "))
        i += 1
    print("Total harvest:", total)
