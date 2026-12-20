from app_server.types import RequestHandlerInterface
from app_config.config import config
from app_storage.storage import storage


def get_object(handler: RequestHandlerInterface, query):
    try:
        key = query["key"][0]
        img = storage.get_object(key)
    except FileNotFoundError:
        handler.send_response(404)
        handler.end_headers()
        return

    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "image/jpg")
    handler.send_header("Content-Length", str(len(img)))
    handler.end_headers()

    handler.wfile.write(img)
    # with storage.get_image(key) as file:
    #   shutil.copyfileobj(img, handler.wfile, length=64 * 1024)
