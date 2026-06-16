import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from scenarios.mock_event import write_event

write_event({
    "source": "attack-scenario",
    "environment": "kubernetes",
    "scenario": "db-direct-access",
    "event_type": "network_connection",
    "src_namespace": "public",
    "src_workload": "unknown-client",
    "dst_namespace": "data",
    "dst_workload": "postgres",
    "dst_port": 5432,
    "severity": "high",
    "message": "Unauthorized workload attempted direct access to database"
})
