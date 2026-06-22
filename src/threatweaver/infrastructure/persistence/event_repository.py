from __future__ import annotations

from pathlib import Path
from typing import Iterable

from threatweaver.shared.jsonl import append_jsonl, read_jsonl, write_jsonl


class EventRepository:
    def __init__(self, path: Path):
        self.path = path

    def reset(self) -> None:
        write_jsonl(self.path, [])

    def append(self, event: dict) -> None:
        append_jsonl(self.path, event)

    def load_all(self) -> list[dict]:
        return list(read_jsonl(self.path))

    def write_all(self, events: Iterable[dict]) -> None:
        write_jsonl(self.path, events)