from __future__ import annotations

import ipaddress
import random
from dataclasses import dataclass
from pathlib import Path

from threatweaver.domain.actors.entities import Actor
from threatweaver.infrastructure.config.loader import load_yaml
from threatweaver.infrastructure.persistence.actor_repository import ActorRepository


@dataclass(frozen=True)
class InitializeActorsResult:
    output_path: Path
    total_count: int
    counts: dict[str, int]
    seed: int


def _generate_unique_ips(
    cidr: str,
    count: int,
    start_offset: int,
    rng: random.Random,
) -> list[str]:
    network = ipaddress.ip_network(cidr)
    hosts = list(network.hosts())

    if start_offset >= len(hosts):
        raise ValueError(f"start_offset is too large for CIDR: {cidr}")

    candidates = hosts[start_offset:]

    if count > len(candidates):
        raise ValueError(
            f"Not enough IP addresses in {cidr}. "
            f"requested={count}, available={len(candidates)}"
        )

    return [str(ip) for ip in rng.sample(candidates, count)]


class InitializeActorsUseCase:
    def __init__(self, config_dir: Path, output_path: Path):
        self.config_dir = config_dir
        self.output_path = output_path

    def execute(self) -> InitializeActorsResult:
        actor_config = load_yaml(self.config_dir / "actors.yaml")
        ip_config = load_yaml(self.config_dir / "ip_ranges.yaml")

        seed = int(actor_config.get("defaults", {}).get("seed", 0))
        rng = random.Random(seed)

        actor_groups = actor_config.get("actors", {})
        ip_ranges = ip_config.get("ranges", {})

        if not actor_groups:
            raise ValueError("actors.yaml requires non-empty 'actors' mapping")

        actors: list[Actor] = []
        counts: dict[str, int] = {}

        for actor_type, group_config in actor_groups.items():
            if actor_type not in ip_ranges:
                raise KeyError(f"Missing IP range for actor_type: {actor_type}")

            count = int(group_config.get("count", 0))
            counts[actor_type] = count

            if count <= 0:
                continue

            ips = _generate_unique_ips(
                cidr=str(ip_ranges[actor_type]["cidr"]),
                count=count,
                start_offset=int(ip_ranges[actor_type].get("start_offset", 0)),
                rng=rng,
            )

            actor_prefix = str(group_config["actor_prefix"])
            username_prefix = str(group_config["username_prefix"])
            role = str(group_config["role"])
            profile = str(group_config["profile"])

            for index, ip in enumerate(ips, start=1):
                actors.append(
                    Actor(
                        actor_id=f"{actor_prefix}-{index:04d}",
                        actor_type=str(actor_type),
                        username=f"{username_prefix}{index:04d}",
                        role=role,
                        profile=profile,
                        source_ip=ip,
                        seed=rng.randint(100000, 999999),
                    )
                )

        ActorRepository(self.output_path).save_all(actors)

        return InitializeActorsResult(
            output_path=self.output_path,
            total_count=len(actors),
            counts=counts,
            seed=seed,
        )