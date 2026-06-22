from __future__ import annotations

import argparse
from pathlib import Path

from threatweaver.application.use_cases.initialize_actors import InitializeActorsUseCase
from threatweaver.application.use_cases.run_simulation import RunSimulationUseCase


DEFAULT_CONFIG_DIR = Path("config/local")
DEFAULT_ACTORS_PATH = Path("data/runtime/actors.json")
DEFAULT_BEHAVIOR_LOG_PATH = Path("data/logs/behavior_events.jsonl")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="threatweaver",
        description="ThreatWeaver cyber range behavior simulation CLI",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    init_parser = subparsers.add_parser(
        "init-actors",
        help="Initialize simulated actors",
    )
    init_parser.add_argument(
        "--config-dir",
        type=Path,
        default=DEFAULT_CONFIG_DIR,
    )
    init_parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_ACTORS_PATH,
    )

    run_parser = subparsers.add_parser(
        "run-simulation",
        help="Run behavior state simulation",
    )
    run_parser.add_argument(
        "--config-dir",
        type=Path,
        default=DEFAULT_CONFIG_DIR,
    )
    run_parser.add_argument(
        "--actors-path",
        type=Path,
        default=DEFAULT_ACTORS_PATH,
    )
    run_parser.add_argument(
        "--log-path",
        type=Path,
        default=DEFAULT_BEHAVIOR_LOG_PATH,
    )
    run_parser.add_argument(
        "--max-steps",
        type=int,
        default=10,
    )
    run_parser.add_argument(
        "--append",
        action="store_true",
        help="Append to existing log file",
    )

    return parser


def handle_init_actors(args: argparse.Namespace) -> int:
    result = InitializeActorsUseCase(
        config_dir=args.config_dir,
        output_path=args.output,
    ).execute()

    print("[ThreatWeaver] Actor initialization completed.")
    print(f"- seed: {result.seed}")
    print(f"- total actors: {result.total_count}")

    for actor_type, count in result.counts.items():
        print(f"- {actor_type}: {count}")

    print(f"- output: {result.output_path}")

    return 0


def handle_run_simulation(args: argparse.Namespace) -> int:
    result = RunSimulationUseCase(
        config_dir=args.config_dir,
        actors_path=args.actors_path,
        log_path=args.log_path,
        max_steps=args.max_steps,
        append=args.append,
    ).execute()

    print("[ThreatWeaver] Simulation completed.")
    print(f"- run_id: {result.run_id}")
    print(f"- actors: {result.actor_count}")
    print(f"- behavior events: {result.event_count}")
    print(f"- log: {result.log_path}")

    return 0


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "init-actors":
        return handle_init_actors(args)

    if args.command == "run-simulation":
        return handle_run_simulation(args)

    parser.error(f"Unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())