from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from importlib.resources import files

static = files("static")


def get_install(handler: RequestHandlerInterface, query):
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/octet-stream")
    handler.end_headers()
    handler.wfile.write(static.joinpath("get.sh").read_bytes())
