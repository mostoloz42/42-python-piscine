#!/usr/bin/env python3

import alchemy

if __name__ == "__main__":
    try:
        print("Accessing the alchemy module using 'import alchemy'")
        print("Testing create_air: " + alchemy.create_air())

        print("Now show that not all functions can be reached")
        print("This will raise an exception")
        print("Testing the hidden create_earth: ", end="")
        print(alchemy.create_earth())
    except Exception as e:
        print("Caught exception:", e)
