#!/usr/bin/env python3

import random
import typing


def gen_event() -> typing.Generator[tuple[str, str]]:
    lst_names: list[str] = ["alice", "bob", "dylan", "sara"]
    lst_actions: list[str] = ["run", "eat", "sleep", "attack",
                              "swim", "climb", "run", "grab", "move"]
    while (True):
        yield ((random.choice(lst_names), random.choice(lst_actions)))


def consume_event(evtLst: list[tuple[str, str]]) -> typing.Generator[
        tuple[str, str]]:
    while (evtLst):
        yield (evtLst.pop(random.randrange(0, len(evtLst))))


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===\n")

    get_event = gen_event()
    for i in range(1000):
        cur_event: tuple[str, str] = next(get_event)
        print("Event", i + 1, ": Player " + cur_event[0],
              "did action " + cur_event[1])

    event_lst: list[tuple[str, str]] = []
    for i in range(10):
        event_lst.append(next(get_event))
    print("Built list of 10 elements:", event_lst)

    for event in consume_event(event_lst):
        print("Got event from list:", event)
        print("Remaining elements in list:", event_lst)
