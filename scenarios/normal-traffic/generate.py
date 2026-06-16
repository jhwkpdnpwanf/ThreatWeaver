import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from scenarios.mock_event import write_event

normal_events = [
    {
        "source": "normal-traffic",
        "environment": "kubernetes",
        "event_type": "http_request",
        "src_namespace": "public",
        "src_workload": "web",
        "dst_namespace": "app",
        "dst_workload": "api",
        "dst_port": 8080,
        "severity": "info",
        "message": "Normal web to api request"
    },
    {
        "source": "normal-traffic",
        "environment": "kubernetes",
        "event_type": "network_connection",
        "src_namespace": "app",
        "src_workload": "api",
        "dst_namespace": "data",
        "dst_workload": "postgres",
        "dst_port": 5432,
        "severity": "info",
        "message": "Normal api to database connection"
    }
]

for event in normal_events:
    write_event(event)
