def build_message(channel: str, payload: str) -> dict:
    return {"id": f"msg-{payload}", "channel": channel, "payload": payload}
