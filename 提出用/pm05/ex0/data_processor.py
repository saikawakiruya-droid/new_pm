from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._buffer: list[str] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        ...

    @abstractmethod
    def ingest(self, data: Any) -> None:
        ...

    def output(self) -> tuple[int, str]:
        if not self._buffer:
            raise IndexError("No data available to output")
        value: str = self._buffer.pop(0)
        rank: int = self._rank - len(self._buffer) - 1
        return (rank, value)

    def _store(self, value: str) -> None:
        self._buffer.append(value)
        self._rank += 1


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            return all(
                isinstance(item, (int, float))
                and not isinstance(item, bool)
                for item in data
            )
        return False

    def ingest(
        self,
        data: int | float | list[int | float],
    ) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            for item in data:
                self._store(str(item))
        else:
            self._store(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return False

    def ingest(
        self,
        data: str | list[str],
    ) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            for item in data:
                self._store(item)
        else:
            self._store(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return all(
                isinstance(k, str) and isinstance(v, str)
                for k, v in data.items()
            )
        if isinstance(data, list):
            return all(
                isinstance(item, dict)
                and all(
                    isinstance(k, str) and isinstance(v, str)
                    for k, v in item.items()
                )
                for item in data
            )
        return False

    def ingest(
        self,
        data: dict[str, str] | list[dict[str, str]],
    ) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, list):
            for item in data:
                self._store(self._format(item))
        else:
            self._store(self._format(data))

    @staticmethod
    def _format(entry: dict[str, str]) -> str:
        level: str = entry.get("log_level", "INFO")
        message: str = entry.get("log_message", "")
        return f"{level}: {message}"


def main(
    numbers: list[int],
    texts: list[str],
    logs: list[dict[str, str]],
) -> None:
    print("=== Code Nexus - Data Processor ===")
    print()

    print("Testing Numeric Processor...")
    num: NumericProcessor = NumericProcessor()
    print(f" Trying to validate input '42': {num.validate(42)}")
    print(f" Trying to validate input 'Hello': {num.validate('Hello')}")
    print(
        " Test invalid ingestion of string 'foo' "
        "without prior validation:"
    )
    try:
        num.ingest("foo")
    except ValueError as e:
        print(f" Got exception: {e}")

    print(f" Processing data: {numbers}")
    num.ingest(numbers)
    print(" Extracting 3 values...")
    for _ in range(3):
        rank, value = num.output()
        print(f" Numeric value {rank}: {value}")
    print()

    print("Testing Text Processor...")
    txt: TextProcessor = TextProcessor()
    print(f" Trying to validate input '42': {txt.validate(42)}")
    print(f" Processing data: {texts}")
    txt.ingest(texts)
    print(" Extracting 1 value...")
    rank, value = txt.output()
    print(f" Text value {rank}: {value}")
    print()

    print("Testing Log Processor...")
    log: LogProcessor = LogProcessor()
    print(f" Trying to validate input 'Hello': {log.validate('Hello')}")
    print(f" Processing data: {logs}")
    log.ingest(logs)
    print(" Extracting 2 values...")
    for _ in range(2):
        rank, value = log.output()
        print(f" Log entry {rank}: {value}")


if __name__ == "__main__":
    main(
        numbers=[1, 2, 3, 4, 5],
        texts=["Hello", "Nexus", "World"],
        logs=[
            {"log_level": "NOTICE", "log_message": "Connection to server"},
            {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
        ],
    )
