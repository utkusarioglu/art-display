from app_types.http import RequestHandlerInterface
from pathlib import Path
import shutil
from app_config.config import config


def get_object(handler: RequestHandlerInterface, query):
    try:
        file_path = Path(config.get_objects_path()) / query["name"][0]
        file_size = file_path.stat().st_size
    except FileNotFoundError:
        handler.send_response(404)
        handler.end_headers()
        return
    # if not file_path.is_file():

    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "image/jpg")
    handler.send_header("Content-Length", str(file_size))
    handler.end_headers()

    with file_path.open("rb") as file:
        shutil.copyfileobj(file, handler.wfile, length=64 * 1024)
