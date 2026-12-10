#!/usr/bin/env python3

import sys
import os
import site


def print_virtual() -> None:
    print("MATRIX STATUS: Welcome to the construct", end="\n\n")
    print("Current Python: " + sys.executable)
    print("Virtual Environment: " + os.environ["VIRTUAL_ENV_PROMPT"])
    print("Environment Path: " + os.environ["VIRTUAL_ENV"], end="\n\n")

    print("SUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting")
    print("the global system.", end="\n\n")

    print("Package installation path:")
    print(site.getsitepackages()[0])


def print_not_virtual() -> None:
    print("MATRIX STATUS: You're still plugged in", end="\n\n")
    print("Current Python: " + sys.executable)
    print("Virtual Environment: Not detected")

    print("WARNING: You're in the global environment!")
    print("The machines can see everything you install.", end="\n\n")

    print("To enter the construct, run:")
    print("python -m venv matrix_env")
    print("source matrix_env/bin/activate # On Unix")
    print("matrix_env\\Scripts\\activate # On Windows")


if __name__ == "__main__":
    if (sys.prefix != sys.base_prefix):
        print_virtual()
    else:
        print_not_virtual()
