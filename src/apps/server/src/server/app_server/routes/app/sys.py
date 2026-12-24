from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from importlib.resources import files
import os
from app_config.config import config

STATIC = files("static")


def get_app_pull_restart(handler: RequestHandlerInterface, query):
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    payload = "PULL_RESTART".encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
    os._exit(42)


def get_app_restart(handler: RequestHandlerInterface, query):
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    payload = "RESTART".encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
    os._exit(44)
