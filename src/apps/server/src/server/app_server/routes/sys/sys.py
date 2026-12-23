from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
import os


def get_reboot(handler: RequestHandlerInterface, query):
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    payload = "REBOOT".encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
    os._exit(60)


def get_shutdown(handler: RequestHandlerInterface, query):
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    payload = "SHUTDOWN".encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
    os._exit(61)
