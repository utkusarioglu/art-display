from app_server.types import RequestHandlerInterface
from app_storage.storage import storage
import json


def get_stats(handler: RequestHandlerInterface, query):
    result = storage.get_stats()
    payload = json.dumps(result).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
