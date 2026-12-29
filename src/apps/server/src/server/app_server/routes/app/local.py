from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from pathlib import Path
from pathlib import Path


def get_exec(handler: RequestHandlerInterface, query):
    filename = "dist/art"
    payload = Path(filename).read_bytes()
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/octet-stream")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)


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

    # storage.save_event(
    #     "server/response",
    #     path=handler.path,
    #     client=handler.get_client(),
    # )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
