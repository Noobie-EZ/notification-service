from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from notification_service.logs import log_status


def test_delivery_status_is_logged() -> None:
    logs: list[dict] = []
    log_status(logs, "msg-1", "delivered")
    assert logs[-1]["status"] == "delivered"