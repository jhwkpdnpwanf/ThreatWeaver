from __future__ import annotations

from datetime import datetime, timezone


# UTC로 시간 출력
def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()

# run_id 생성
def make_run_id(prefix: str = "run") -> str:
    return f"{prefix}-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}"