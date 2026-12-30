from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from app_logger import logger
import os


def get_reboot(handler: RequestHandlerInterface, query):
    logger.info("Rebooting")
    payload = "REBOOT".encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
    os._exit(60)


def get_shutdown(handler: RequestHandlerInterface, query):
    logger.info("Shutting down")
    payload = "SHUTDOWN".encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
    os._exit(61)
