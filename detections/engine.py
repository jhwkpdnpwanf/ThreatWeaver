import json
from pathlib import Path
from collections import Counter
from parser import load_events

ROOT = Path(__file__).resolve().parents[1]
RULE_DIR = ROOT / "detections" / "rules"
OUTPUT_FILE = ROOT / "logs" / "alerts.jsonl"

def load_rules():
    rules = []
    for path in RULE_DIR.glob("*.json"):
        with path.open("r", encoding="utf-8") as f:
            rules.append(json.load(f))
    return rules

def match_simple_conditions(event, conditions):
    for key, expected in conditions.items():
        if key in ("src_namespace_not_in", "min_count_by_username"):
            continue
        if event.get(key) != expected:
            return False

    if "src_namespace_not_in" in conditions:
        blocked = conditions["src_namespace_not_in"]
        if event.get("src_namespace") in blocked:
            return False

    return True

def main():
    events = load_events()
    rules = load_rules()
    alerts = []

    login_fail_counter = Counter()
    for event in events:
        if event.get("event_type") == "login_failed" and event.get("username"):
            login_fail_counter[event["username"]] += 1

    for rule in rules:
        conditions = rule.get("conditions", {})
        if "min_count_by_username" in conditions:
            threshold = conditions["min_count_by_username"]
            for username, count in login_fail_counter.items():
                if count >= threshold:
                    alerts.append({
                        "rule_id": rule["id"],
                        "rule_name": rule["name"],
                        "severity": rule["severity"],
                        "username": username,
                        "count": count,
                        "recommendation": rule["recommendation"]
                    })
            continue

        for event in events:
            if match_simple_conditions(event, conditions):
                alerts.append({
                    "rule_id": rule["id"],
                    "rule_name": rule["name"],
                    "severity": rule["severity"],
                    "event": event,
                    "recommendation": rule["recommendation"]
                })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        for alert in alerts:
            f.write(json.dumps(alert, ensure_ascii=False) + "\n")

    if not alerts:
        print("[ThreatWeaver] No alerts detected.")
    else:
        for alert in alerts:
            print(f"[{alert['severity'].upper()}] {alert['rule_id']} {alert['rule_name']}")
            print(f"  recommendation: {alert['recommendation']}")

if __name__ == "__main__":
    main()
