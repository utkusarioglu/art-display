from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from pathlib import Path


def get_install_app(handler: RequestHandlerInterface, query):
    filename = "dist/debian32/art"
    payload = Path(filename).read_bytes()
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/octet-stream")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
