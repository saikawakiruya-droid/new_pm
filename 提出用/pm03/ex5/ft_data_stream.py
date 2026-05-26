#!/usr/bin/env python3
import random
import typing


def gen_event(
    players: list[str],
    actions: list[str],
) -> typing.Generator[tuple[str, str], None, None]:
    """`(player, action)` を無限に yield するイベント生成ジェネレータ。"""
    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(
    events: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    """渡されたイベントリストからランダムに 1 件選び、リストから削除して yield する。"""
    while events:
        index: int = random.randint(0, len(events) - 1)
        event: tuple[str, str] = events[index]
        del events[index]
        yield event


def ft_data_stream(
    players: list[str],
    actions: list[str],
) -> None:
    """ジェネレータでイベントストリームを生成・消費するデモ。

    `gen_event()` から 1000 件のイベントを次々に取り出して出力し、
    その後 10 件のリストを別ストリームから生成して `consume_event()`
    でランダムに消費する。プレイヤー名・アクション名はテスト時に
    差し替え可能なよう `__main__` 側で構築して渡す。
    """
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
