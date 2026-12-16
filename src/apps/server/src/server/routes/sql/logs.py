from app_storage.storage import storage
from app_types.http import RequestHandlerInterface
import json


def get_sql_all_logs(handler: RequestHandlerInterface, query):
    logs = storage.get_all_logs()
    payload = json.dumps(logs).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
