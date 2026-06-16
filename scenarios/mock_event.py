import json
from pathlib import Path
from datetime import datetime, timezone

LOG_DIR = Path(__file__).resolve().parents[1] / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)
EVENT_FILE = LOG_DIR / "events.jsonl"

def now():
    return datetime.now(timezone.utc).isoformat()

def write_event(event):
    event.setdefault("timestamp", now())
    with EVENT_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")
    print(f"[event] {event.get('event_type')} severity={event.get('severity')} message={event.get('message')}")
