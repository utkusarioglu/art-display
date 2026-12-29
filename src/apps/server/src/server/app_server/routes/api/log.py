from app_storage.storage import storage
from app_server.types import RequestHandlerInterface


def get_log(handler: RequestHandlerInterface, query):
    try:
        with open("art.log", "r") as f:
            payload = f.read().encode("utf-8")
    except Exception as e:
        handler.send_response(404)
        handler.add_cors_headers()
        handler.send_header("Content-Type", "text/plain")
        handler.end_headers()
        handler.wfile.write(str(e).encode("utf-8"))
        return

    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
