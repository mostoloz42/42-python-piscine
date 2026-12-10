#!/usr/bin/env python3

def print_days(total_days: int, current_day: int) -> None:
    if (current_day <= total_days):
        print("Day", current_day)
        print_days(total_days, current_day + 1)


def ft_count_harvest_recursive() -> None:
    days: int = int(input("Days until harvest: "))
    print_days(days, 1)
    print("Harvest time!")
