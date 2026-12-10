#!/usr/bin/env python3

import sys


if __name__ == "__main__":
    try:
        if (len(sys.argv) != 2):
            raise Exception("Usage: ft_ancient_text.py <file>")
        print("=== Cyber Archives Recovery & Preservation ===")
        filename: str = sys.argv[1]
        print("Accessing file '" + filename + "'")
        reader = open(filename, "r")
        text: str = reader.read()
        print("---\n\n" + text + "\n\n---")
        reader.close()
        print("File '" + filename + "' closed\n")

        new_text: list[str] = text.split("\n")
        print("Transforming data:\n---\n")
        for line in new_text:
            print(line + "#")
        print("\n---")

        print("Enter new file name (or empty): ", end="", flush=True)
        filename = (sys.stdin.readline()).strip()
        if (filename == ""):
            print("Not saving data")
        else:
            writer = open(filename, "w")
            print("Saving data to '" + filename + "'")
            i: int = 0
            while i < len(new_text):
                writer.write(new_text[i] + "#")
                i += 1
                if (i != len(new_text)):
                    writer.write("\n")
            writer.close()
            print("Data saved to '" + filename + "'")

    except KeyboardInterrupt:
        sys.stderr.write("\nKeyboard interruption detected, shutting down...")
    except Exception as e:
        sys.stderr.write("[STDERR] ")
        if (len(sys.argv) != 2):
            sys.stderr.write(str(e))
        else:
            error: str = (("Error opening file '" + filename + "': " + str(e)))
            sys.stderr.write(error)
