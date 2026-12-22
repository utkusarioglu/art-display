from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
import json


def get_sql_all_object(handler: RequestHandlerInterface, query):
    images = storage.get_all("objects")
    payload = json.dumps(images).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)


def get_sql_all_image(handler: RequestHandlerInterface, query):
    images = storage.get_all("image/details")
    payload = json.dumps(images).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)


def get_sql_all_events(handler: RequestHandlerInterface, query):
    logs = storage.get_all("events")
    payload = json.dumps(logs).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)


def get_sql_all_view(handler: RequestHandlerInterface, query):
    logs = storage.get_all("views")
    payload = json.dumps(logs).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
