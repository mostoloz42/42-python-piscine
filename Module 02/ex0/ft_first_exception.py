#!/usr/bin/env python3

def input_temperature(temp: str) -> int:
    return (int(temp))


def test_temperature() -> None:
    try:
        print("Input data is '25'")
        temp: str = "25"
        nmb1: int = input_temperature(temp)
        print("Temperature is now", nmb1, "ºC")
        print("\nInput data is 'abc'")
        temp = "abc"
        nmb2: int = input_temperature(temp)
        print(nmb2)
    except ValueError:
        print("Caught exception on input '" + temp + "': Invalid input")


if __name__ == "__main__":
    test_temperature()
    print("\nAll tests completed, program didn't crash!")
