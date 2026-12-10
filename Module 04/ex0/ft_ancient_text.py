#!/usr/bin/env python3

import sys


if __name__ == "__main__":
    try:
        if (len(sys.argv) != 2):
            raise Exception("Usage: ft_ancient_text.py <file>")
        print("=== Cyber Archives Recovery ===")
        print("Accessing file '" + sys.argv[1] + "'")
        reader = open(sys.argv[1], "r")
        print("---\n\n" + reader.read() + "\n\n---")
        reader.close()
        print("File '" + sys.argv[1] + "' closed")
    except Exception as e:
        if (len(sys.argv) != 2):
            print(e)
        else:
            print("Error opening file", sys.argv[1] + ":", e)
