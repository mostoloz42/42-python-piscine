#!/usr/bin/env python3

import sys

if __name__ == "__main__":
    print("=== Command Quest ===\n")
    print("Program name: " + sys.argv[0])
    i: int = 1
    length: int = len(sys.argv)
    if (length < 2):
        print("No arguments provided!")
    else:
        print("Arguments received:", length - 1)
        while (i < length):
            print("Argument ", i, ": ", sys.argv[i], sep="")
            i += 1
    print("Total arguments:", length)
