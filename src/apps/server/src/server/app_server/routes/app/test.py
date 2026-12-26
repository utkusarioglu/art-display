from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from importlib.resources import files


def get_test(handler: RequestHandlerInterface, query):
    result = storage.save_genre_list(["A", "b", "a"])
    payload = str(result).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
