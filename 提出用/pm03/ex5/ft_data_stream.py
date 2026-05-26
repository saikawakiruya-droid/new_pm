#!/usr/bin/env python3
import random
import typing


def gen_event(
    players: list[str],
    actions: list[str],
) -> typing.Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(
    events: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        index: int = random.randint(0, len(events) - 1)
        event: tuple[str, str] = events[index]
        del events[index]
        yield event


def ft_data_stream(
    players: list[str],
    actions: list[str],
) -> None:
    print("=== Game Data Stream Processor ===")

    stream: typing.Generator[tuple[str, str], None, None] = (
        gen_event(players, actions)
    )
    for i in range(1000):
        name, action = next(stream)
        print(f"Event {i}: Player {name} did action {action}")

    new_stream: typing.Generator[tuple[str, str], None, None] = (
        gen_event(players, actions)
    )
    events: list[tuple[str, str]] = [
        next(new_stream) for _ in range(10)
    ]
    print(f"Built list of 10 events: {events}")

    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    players: list[str] = ["alice", "bob", "charlie", "dylan"]
    actions: list[str] = [
        "run",
        "eat",
        "sleep",
        "grab",
        "move",
        "climb",
        "swim",
        "release",
        "use",
    ]

    ft_data_stream(players, actions)
