from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from notification_service.worker import validate_channel


def test_invalid_channel_is_rejected() -> None:
    assert validate_channel("fax") is False
    assert validate_channel("email") is True
