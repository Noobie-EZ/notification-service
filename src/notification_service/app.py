import os

from flask import Flask, jsonify, request

from .logs import log_status
from .queue import build_message
from .worker import move_to_dead_letter, process_with_retry, validate_channel


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["messages"] = []
    app.config["dead_letter"] = []
    app.config["logs"] = []

    @app.post("/messages")
    def create_message():
        payload = request.get_json(force=True)
        channel = str(payload["channel"])
        if not validate_channel(channel):
            return jsonify({"error": "invalid_channel"}), 400
        message = build_message(channel, str(payload["payload"]))
        app.config["messages"].append(message)
        log_status(app.config["logs"], message["id"], "queued")
        return jsonify(message), 201

    @app.post("/messages/process")
    def process_message():
        if not app.config["messages"]:
            return jsonify({"processed": 0})
        message = app.config["messages"].pop(0)
        attempts: list[str] = []
        processed = process_with_retry(attempts.append, message["id"], 2)
        if processed == 0:
            move_to_dead_letter(app.config["dead_letter"], message)
            log_status(app.config["logs"], message["id"], "dead-letter")
        else:
            log_status(app.config["logs"], message["id"], "delivered")
        return jsonify({"processed": processed})

    @app.get("/logs")
    def get_logs():
        return jsonify({"items": app.config["logs"]})

    return app


if __name__ == "__main__":
    create_app().run(port=int(os.getenv("APP_PORT", "8103")))
