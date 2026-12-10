#!/usr/bin/env python3

from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    ingest_data: list[Any]
    output_index: int
    processed_num: int

    def __init__(self) -> None:
        self.ingest_data = list()
        self.output_index = 0
        self.processed_num = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if (len(self.ingest_data) > 0):
            self.output_index += 1
            return (self.output_index - 1, self.ingest_data.pop(0))
        else:
            raise Exception("There are no more elements to output!")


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
                        self.processed_num += 1
                else:
                    self.ingest_data.append(data)
                    self.processed_num += 1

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
                        self.processed_num += 1
                else:
                    self.ingest_data.append(data)
                    self.processed_num += 1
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
                        self.processed_num += 1
                else:
                    for v in data.values():
                        value += v
                        count += 1
                        if (count < len(list(data.values()))):
                            value += ": "
                    self.ingest_data.append(value)
                    self.processed_num += 1
            else:
                raise Exception("Improper log data")
        except Exception as e:
            print("Got exception:", e)


class DataStream():
    proc_list: list[DataProcessor]

    def __init__(self) -> None:
        self.proc_list = list()

    def register_processor(self, proc: DataProcessor) -> None:
        try:
            self.proc_list.append(proc)
        except Exception as e:
            print(e)

    def process_stream(self, stream: list[Any]) -> None:
        try:
            found: bool = False
            for i in stream:
                for j in self.proc_list:
                    if (j.validate(i)):
                        j.ingest(i)
                        found = True
                if (not found):
                    print("DataStream error - Can't process element in stream",
                          i)
                found = False
        except Exception as e:
            print(e)

    def print_stats(self) -> None:
        print("== DataStream statistics ==")
        if (len(self.proc_list) > 0):
            for i in self.proc_list:
                print(i.__class__.__name__, ": total ", i.processed_num,
                      " items processed, remaining ", len(i.ingest_data),
                      " on processor", sep="")
        else:
            print("No processor found, no data")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")

    print("Initializing Data Stream...")
    d_stream = DataStream()

    d_stream.print_stats()

    print("\nRegistering Numeric Proccessor")
    d_stream.register_processor(NumericProcessor())

    data: list[Any] = ['Hello world', [3.14, -1, 2.71],
                       [{'log_level': 'WARNING',
                         'log_message': 'Telnet access! Use ssh instead'},
                       {'log_level': 'INFO',
                        'log_message': 'User wil is connected'}], 42,
                       ['Hi', 'five']]
    print("Send first batch of data on stream:", data)
    d_stream.process_stream(data)

    d_stream.print_stats()

    print("\nRegistering other data processors")
    d_stream.register_processor(TextProcessor())
    d_stream.register_processor(LogProcessor())
    print("Send the same batch of data")
    d_stream.process_stream(data)
    d_stream.print_stats()

    print("Consume some elements from the data processors:",
          "Numeric 3, Text 2, Log 1")
    for i in d_stream.proc_list:
        if i.validate(1):
            for j in range(3):
                i.output()
        elif (i.validate("test")):
            for j in range(2):
                i.output()
        elif (i.validate(dict())):
            i.output()
    d_stream.print_stats()
