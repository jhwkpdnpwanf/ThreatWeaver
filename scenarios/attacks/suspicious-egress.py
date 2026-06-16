import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from scenarios.mock_event import write_event

write_event({
    "source": "attack-scenario",
    "environment": "kubernetes",
    "scenario": "suspicious-egress",
    "event_type": "egress_connection",
    "src_namespace": "app",
    "src_workload": "api",
    "dst_namespace": "external",
    "dst_workload": "unknown-external-host",
    "dst_port": 443,
    "severity": "high",
    "message": "Application workload attempted suspicious outbound connection"
})
