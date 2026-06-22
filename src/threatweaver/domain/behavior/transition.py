from __future__ import annotations

import random


# 다음 행동 선택 함수 (weight 따라)
def choose_next_state(transitions: dict[str, float], rng: random.Random) -> str:
    if not transitions:
        raise ValueError("Transitions cannot be empty")

    states = list(transitions.keys())
    weights = list(transitions.values())

    if any(weight < 0 for weight in weights):
        raise ValueError("Transition weights cannot be negative")

    if sum(weights) <= 0:
        raise ValueError("Transition weights must have a positive sum")

    return rng.choices(states, weights=weights, k=1)[0]