#!/usr/bin/env python3

import sys


def process_scores(args: list[str]) -> list[int]:
    i: int = 1
    scores: list[int] = []
    while (i < len(args)):
        try:
            scores.append(int(args[i]))
        except Exception:
            print("Invalid parameter: '", args[i], "'", sep="")
        i += 1
    return (scores)


if __name__ == "__main__":
    print("=== Player Score Analytics ===\n")
    try:
        scores: list[int] = process_scores(sys.argv)
        if (len(scores) < 1):
            raise Exception("No scores provided. Usage: python3 "
                            "ft_score_analytics.py <score1> <score2> ...")
        print("Scores processed: [", end="")
        i: int = 0
        while (i < len(scores)):
            print(scores[i], end="")
            i += 1
            if (i != len(scores)):
                print(", ", end="")
        print("]")
        print("Total players:", len(scores))
        print("Total score:", sum(scores))
        print("Average score:", (sum(scores) / len(scores)))
        print("High score:", max(scores))
        print("Low score:", min(scores))
        print("Score range:", max(scores) - min(scores))
    except Exception as e:
        print(e)
