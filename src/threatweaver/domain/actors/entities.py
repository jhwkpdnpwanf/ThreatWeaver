from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Actor:
    actor_id: str
    actor_type: str
    username: str
    role: str
    profile: str
    source_ip: str
    seed: int

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Actor":
        return cls(
            actor_id=str(data["actor_id"]),
            actor_type=str(data["actor_type"]),
            username=str(data["username"]),
            role=str(data["role"]),
            profile=str(data["profile"]),
            source_ip=str(data["source_ip"]),
            seed=int(data["seed"]),
        )