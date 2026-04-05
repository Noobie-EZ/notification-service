def log_status(logs: list[dict], message_id: str, status: str) -> None:
    logs.append({"message_id": message_id, "status": status})
