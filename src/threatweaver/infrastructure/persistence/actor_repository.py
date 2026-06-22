from __future__ import annotations

import json
from pathlib import Path

from threatweaver.domain.actors.entities import Actor


class ActorRepository:
    def __init__(self, path: Path):
        self.path = path

    def save_all(self, actors: list[Actor]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)

        payload = [actor.to_dict() for actor in actors]

        with self.path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)

    def load_all(self) -> list[Actor]:
        if not self.path.exists():
            raise FileNotFoundError(f"Actor runtime file not found: {self.path}")

        with self.path.open("r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, list):
            raise ValueError(f"Actor runtime file must contain a list: {self.path}")

        return [Actor.from_dict(item) for item in data]