#!/usr/bin/env python3

from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    ingest_data: list[Any]
    output_index: int

    def __init__(self) -> None:
        self.ingest_data = list()
        self.output_index = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        self.output_index += 1
        return (self.output_index - 1, self.ingest_data.pop(0))


class NumericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if (isinstance(data, list)):
            for i in data:
                if (not isinstance(i, int) and not isinstance(i, float)):
                    return False
            return (True)
        else:
            return (isinstance(data, int) or isinstance(data, float))

    def ingest(self, data: int | float | list[int | float]) -> None:
        try:
            if (self.validate(data)):
                if (isinstance(data, list)):
                    for i in data:
                        self.ingest_data.append(i)
                else:
                    self.ingest_data.append(data)
            else:
                raise Exception("Improper numeric data")
        except Exception as e:
            print("Got exception:", e)


class TextProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if (isinstance(data, list)):
            for i in data:
                if (not isinstance(i, str)):
                    return False
            return (True)
        else:
            return (isinstance(data, str))

    def ingest(self, data: str | list[str]) -> None:
        try:
            if (self.validate(data)):
                if (isinstance(data, list)):
                    for i in data:
                        self.ingest_data.append(i)
                else:
                    self.ingest_data.append(data)
            else:
                raise Exception("Improper text data")
        except Exception as e:
            print("Got exception:", e)


class LogProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if (isinstance(data, list)):
            for i in data:
                if (not isinstance(i, dict)):
                    return False
            return (True)
        else:
            return (isinstance(data, dict))

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        try:
            value: str = ""
            count: int = 0
            if (self.validate(data)):
                if (isinstance(data, list)):
                    for i in data:
                        value = ""
                        count = 0
                        for v in i.values():
                            value += v
                            count += 1
                            if (count < len(list(i.values()))):
                                value += ": "
                        self.ingest_data.append(value)
                else:
                    for v in data.values():
                        value += v
                        count += 1
                        if (count < len(list(data.values()))):
                            value += ": "
                    self.ingest_data.append(value)
            else:
                raise Exception("Improper log data")
        except Exception as e:
            print("Got exception:", e)


def print_str_dict(dict_text: tuple[int, str]) -> None:
    list_out: list[str] = dict_text[1].split("'")
    dict_out: dict[str, str] = dict()
    x: int = 1
    while (x < len(list_out)):
        dict_out[list_out[x]] = list_out[x + 2]
        x += 4
    print("\n Text value ", dict_text[0], sep="", end="")
    for j in dict_out.values():
        print(": " + j, end="")


if __name__ == "__main__":
    num_proc: NumericProcessor = NumericProcessor()
    print("Testing numeric processor...")
    print(" Trying to validate input '42':",
          num_proc.validate(42))
    print(" Trying to validate input 'Hello':",
          num_proc.validate("Hello"))
    print(" Test invalid ingestion of string 'foo'",
          "without prior validation:")
    num_proc.ingest("foo")

    print(" Processing data [1, 2, 3, 4, 5]")
    num_proc.ingest([1, 2, 3, 4, 5])
    print(" Extracting 3 values...")
    for i in range(3):
        out: tuple[int, str] = num_proc.output()
        print(" Numeric value ", out[0], ": ", out[1], sep="")

    print("\nTesting text processor...")
    text_proc: TextProcessor = TextProcessor()
    print(" Trying to validate input '42':",
          text_proc.validate(42))

    print(" Processing data ['Hello', 'Nexus', 'World']")
    text_proc.ingest(["Hello", "Nexus", "World"])
    print(" Extracting 1 value...")
    out = text_proc.output()
    print(" Text value ", out[0], ": ", out[1], sep="")

    print("\nTesting text processor...")
    log_proc: LogProcessor = LogProcessor()
    print(" Trying to validate input 'Hello':",
          log_proc.validate("Hello"))

    print(" Processing data [{'log_level': 'NOTICE', 'log_message':",
          "'Connection to server'}, {'log_level': 'ERROR', 'log_message':",
          " 'Unauthorized access!!'}]")
    log_proc.ingest([{'log_level': 'NOTICE',
                      'log_message': 'Connection to server'},
                     {'log_level': 'ERROR',
                      'log_message': 'Unauthorized access!!'}])
    print(" Extracting 2 values...")
    for c in range(2):
        out = log_proc.output()
        print(" Log entry ", out[0], ": ", out[1], sep="")
