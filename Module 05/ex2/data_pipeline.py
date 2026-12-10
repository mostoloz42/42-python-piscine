#!/usr/bin/env python3

from typing import Any, Protocol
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
            raise Exception("No data left to output")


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


class ExportPlugin(Protocol):

    @abstractmethod
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSVPlugin(ExportPlugin):

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        i: int = 0
        while (i < len(data)):
            print(data[i][1], end="")
            i += 1
            if (i < len(data)):
                print(",", end="")
            else:
                print("")


class JSONPlugin(ExportPlugin):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        print("{", end="")
        i: int = 0
        while (i < len(data)):
            print('"item_', data[i][0], '": "', data[i][1], sep="", end="")
            i += 1
            if (i < len(data)):
                print('", ', end="")
            else:
                print('"}')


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
        print("\n== DataStream statistics ==")
        if (len(self.proc_list) > 0):
            for i in self.proc_list:
                print(i.__class__.__name__, ": total ", i.processed_num,
                      " items processed, remaining ", len(i.ingest_data),
                      " on processor", sep="")
        else:
            print("No processor found, no data")
        print("")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for j in self.proc_list:
            tup_list: list[tuple[int, str]] = list()
            i: int = 0
            while (i < nb and len(j.ingest_data) > 0):
                tup: tuple[int, str] = j.output()
                tup_list.append(tup)
                i += 1
            plugin.process_output(tup_list)


if __name__ == "__main__":
    try:
        print("=== Code Nexus - Data Pipeline ===\n")

        print("Initializing Data Stream...")
        d_stream = DataStream()

        d_stream.print_stats()

        print("Registering Proccessors")
        d_stream.register_processor(NumericProcessor())
        d_stream.register_processor(TextProcessor())
        d_stream.register_processor(LogProcessor())

        data: list[Any] = ['Hello world', [3.14, -1, 2.71],
                           [{'log_level': 'WARNING',
                             'log_message': 'Telnet access! Use ssh instead'},
                           {'log_level': 'INFO',
                            'log_message': 'User wil is connected'}], 42,
                           ['Hi', 'five']]
        print("Send first batch of data on stream:", data)
        d_stream.process_stream(data)

        d_stream.print_stats()

        print("Send 3 processed data from each processor to a CSV plugin:")
        d_stream.output_pipeline(3, CSVPlugin())
        d_stream.print_stats()

        data = [21, ['I hate AI', 'LLMs are disgusting', 'Stay healthy'],
                [{'log_level': 'ERROR', 'log_message': '500 server crash'},
                 {'log_level': 'NOTICE',
                  'log_message': 'Certificate expires in 10 days'}],
                [32, 42, 64, 84, 128, 168], 'World hello']
        d_stream.process_stream(data)
        d_stream.print_stats()

        print("Send 5 processed data from each processor to a CSV plugin:")
        d_stream.output_pipeline(5, JSONPlugin())
        d_stream.print_stats()

    except Exception as e:
        print(e)
