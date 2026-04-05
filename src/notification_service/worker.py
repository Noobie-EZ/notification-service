def validate_channel(channel: str) -> bool:
    return channel in {"email", "sms", "push"}


def process_with_retry(handler, message: str, retries: int) -> int:
    for _ in range(retries):
        handler(message)
    return retries


def move_to_dead_letter(bucket: list[dict], message: dict) -> None:
    bucket.append(message)
