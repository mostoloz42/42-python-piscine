#!/usr/bin/env python3

def print_info(name: str, height: int, age: int) -> None:
    print("Plant:", name)
    print("Height:", height, "cm")
    print("Age:", age, "days")


if __name__ == "__main__":
    name: str = "Rose"
    height: int = 10
    age: int = 30
    print_info(name, height, age)
