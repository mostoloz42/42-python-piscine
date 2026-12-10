#!/usr/bin/env python3

def input_temperature(temp: str) -> int:
    nmb: int = int(temp)
    if (nmb > 40):
        raise Exception("Temperature is too hot for a plant (max is 40ºC)")
    if (nmb < 0):
        raise Exception("Temperature is too cold for a plant (min is 0ºC)")
    return (nmb)


def test_temperature() -> None:
    try:
        print("Input data is '25'")
        temp: str = "25"
        nmb1: int = input_temperature(temp)
        print("Temperature is now", nmb1, "ºC")
    except Exception as e:
        print("Caught exception on input '" + temp + "':", e)
    try:
        print("\nInput data is 'abc'")
        temp = "abc"
        nmb2 = input_temperature(temp)
        print("Temperature is now", nmb2, "ºC")
    except Exception as e:
        print("Caught exception on input '" + temp + "':", e)
    try:
        print("\nInput data is '100'")
        temp = "100"
        nmb3 = input_temperature(temp)
        print("Temperature is now", nmb3, "ºC")
    except Exception as e:
        print("Caught exception on input '" + temp + "':", e)
    try:
        print("\nInput data is '-50'")
        temp = "-50"
        nmb4 = input_temperature(temp)
        print("Temperature is now", nmb4, "ºC")
    except Exception as e:
        print("Caught exception on input '" + temp + "':", e)


if __name__ == "__main__":
    test_temperature()
    print("\nAll tests completed, program didn't crash!")
