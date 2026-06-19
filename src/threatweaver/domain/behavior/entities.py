from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BehaviorState:
    name: str
    action: str | None
    transitions: dict[str, float]
    end: bool = False


@dataclass(frozen=True)
class BehaviorProfile:
    start_state: str
    states: dict[str, BehaviorState]

    @classmethod
    def from_dict(cls, data: dict) -> "BehaviorProfile":
        if "start_state" not in data:
            raise ValueError("Behavior profile requires 'start_state'")

        if "states" not in data or not isinstance(data["states"], dict):
            raise ValueError("Behavior profile requires mapping 'states'")

        states: dict[str, BehaviorState] = {}

        for name, raw_state in data["states"].items():
            if raw_state is None:
                raw_state = {}

            if not isinstance(raw_state, dict):
                raise ValueError(f"State must be a mapping: {name}")

            transitions = raw_state.get("transitions", {}) or {}

            if not isinstance(transitions, dict):
                raise ValueError(f"State transitions must be a mapping: {name}")

            states[name] = BehaviorState(
                name=name,
                action=raw_state.get("action"),
                transitions={str(k): float(v) for k, v in transitions.items()},
                end=bool(raw_state.get("end", False)),
            )

        start_state = str(data["start_state"])

        if start_state not in states:
            raise ValueError(f"start_state does not exist in states: {start_state}")

        for state in states.values():
            for next_state in state.transitions:
                if next_state not in states:
                    raise ValueError(
                        f"State '{state.name}' transitions to unknown state '{next_state}'"
                    )

        return cls(
            start_state=start_state,
            states=states,
        )