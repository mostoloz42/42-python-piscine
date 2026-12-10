#!/usr/bin/env python3


def garden_operations(code: int) -> None:
    try:
        print("Testing operation ", code, "...", sep="")
        match code:
            case 0:
                int("abc")
            case 1:
                print((2 / 0))
            case 2:
                open("amongus.txt")
            case 3:
                print("amongus" + 5)
            case _:
                print("Operation completed succesfully")
    except Exception as e:
        print("Caught ", e.__class__.__name__, ": ", e, sep="")


if __name__ == "__main__":
    garden_operations(0)
    garden_operations(1)
    garden_operations(2)
    garden_operations(3)
    garden_operations(4)
    print("\nAll error types tested succesfully!")
