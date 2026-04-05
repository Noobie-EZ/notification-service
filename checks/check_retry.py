from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from notification_service.worker import process_with_retry


def test_failed_notification_is_retried() -> None:
    attempts: list[str] = []
    result = process_with_retry(attempts.append, "email-1", 2)
    assert result == 2
    assert len(attempts) == 2
