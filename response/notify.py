import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALERT_FILE = ROOT / "logs" / "alerts.jsonl"

def main():
    if not ALERT_FILE.exists():
        print("[response] No alerts found. Run `make detect` first.")
        return

    alerts = []
    with ALERT_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                alerts.append(json.loads(line))

    if not alerts:
        print("[response] No response needed.")
        return

    print("[response] Response recommendations")
    for alert in alerts:
        print(f"- {alert['rule_id']} {alert['rule_name']} ({alert['severity']})")
        print(f"  action: {alert['recommendation']}")

if __name__ == "__main__":
    main()
