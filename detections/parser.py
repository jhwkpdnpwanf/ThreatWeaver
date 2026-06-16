import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVENT_FILE = ROOT / "logs" / "events.jsonl"

def load_events():
    if not EVENT_FILE.exists():
        return []
    events = []
    with EVENT_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                events.append(json.loads(line))
    return events
