from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
import json


def get_sql_query_paths(handler: RequestHandlerInterface, query):
    result = storage.get_queries()
    payload = json.dumps(result).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
