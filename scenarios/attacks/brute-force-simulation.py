import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from scenarios.mock_event import write_event

for i in range(10):
    write_event({
        "source": "attack-scenario",
        "environment": "kubernetes",
        "scenario": "brute-force-simulation",
        "event_type": "login_failed",
        "src_namespace": "public",
        "src_workload": "user-client",
        "dst_namespace": "app",
        "dst_workload": "api",
        "username": "admin",
        "severity": "medium",
        "message": f"Repeated login failure attempt #{i + 1}"
    })
