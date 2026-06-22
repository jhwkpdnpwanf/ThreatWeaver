from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path

from threatweaver.domain.actors.entities import Actor
from threatweaver.domain.behavior.entities import BehaviorProfile
from threatweaver.domain.behavior.transition import choose_next_state
from threatweaver.infrastructure.config.loader import load_yaml
from threatweaver.infrastructure.persistence.actor_repository import ActorRepository
from threatweaver.infrastructure.persistence.event_repository import EventRepository
from threatweaver.shared.time import make_run_id, utc_now_iso


@dataclass(frozen=True)
class RunSimulationResult:
    run_id: str
    actor_count: int
    event_count: int
    log_path: Path


class RunSimulationUseCase:
    def __init__(
        self,
        config_dir: Path,
        actors_path: Path,
        log_path: Path,
        max_steps: int,
        append: bool = False,
    ):
        self.config_dir = config_dir
        self.actors_path = actors_path
        self.log_path = log_path
        self.max_steps = max_steps
        self.append = append

    def execute(self) -> RunSimulationResult:
        if self.max_steps <= 0:
            raise ValueError("max_steps must be positive")

        actors = ActorRepository(self.actors_path).load_all()
        events = EventRepository(self.log_path)

        if not self.append:
            events.reset()

        run_id = make_run_id()
        event_count = 0

        for actor in actors:
            profile = self._load_profile(actor)
            rng = random.Random(actor.seed)
            current_state = profile.start_state

            for step in range(1, self.max_steps + 1):
                state = profile.states[current_state]

                if state.end:
                    break

                if state.action:
                    events.append(
                        {
                            "run_id": run_id,
                            "timestamp": utc_now_iso(),
                            "step": step,
                            "actor_id": actor.actor_id,
                            "actor_type": actor.actor_type,
                            "username": actor.username,
                            "role": actor.role,
                            "source_ip": actor.source_ip,
                            "state": state.name,
                            "action": state.action,
                        }
                    )
                    event_count += 1

                if not state.transitions:
                    break

                current_state = choose_next_state(state.transitions, rng)

        return RunSimulationResult(
            run_id=run_id,
            actor_count=len(actors),
            event_count=event_count,
            log_path=self.log_path,
        )

    def _load_profile(self, actor: Actor) -> BehaviorProfile:
        profile_path = self.config_dir / "behavior_profiles" / actor.profile
        profile_data = load_yaml(profile_path)
        return BehaviorProfile.from_dict(profile_data)