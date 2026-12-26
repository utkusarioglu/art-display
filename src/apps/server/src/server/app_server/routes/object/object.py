from app_server.types import RequestHandlerInterface
from app_config.config import config
from app_storage.storage import storage


def get_object(handler: RequestHandlerInterface, query):
    try:
        key = query["key"][0]
        download = query.get("download", ["false"])[0] == "true"
        obj = storage.get_object(key)
    except FileNotFoundError:
        handler.send_response(404)
        handler.end_headers()
        return
    storage.save_event(
        "server/response",
        path=handler.path,
        key=key,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    # TODO why image/jpg? this should be read from the db
    handler.send_header("Content-Type", obj["content_type"])
    handler.send_header("Content-Length", obj["size"])
    if download:
        handler.send_header(
            "Content-Disposition",
            f"attachment; filename={key}",
        )
    handler.end_headers()

    handler.wfile.write(obj["image"])
