from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from notification_service.worker import move_to_dead_letter


def test_failed_message_moves_to_dead_letter() -> None:
    bucket: list[dict] = []
    move_to_dead_letter(bucket, {"id": "msg-1"})
    assert bucket[0]["id"] == "msg-1"
