from app_types.http import RequestHandlerInterface
from pathlib import Path
import shutil


def get_image(handler: RequestHandlerInterface, query):
    file_path = Path("/some/cache/file.bin")

    if not file_path.is_file():
        handler.send_response(404)

    file_size = file_path.stat().st_size

    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/octet-stream")
    handler.send_header("Content-Length", str(file_size))
    handler.end_headers()

    with file_path.open("rb") as file:
        shutil.copyfileobj(file, handler.wfile, length=64 * 1024)
