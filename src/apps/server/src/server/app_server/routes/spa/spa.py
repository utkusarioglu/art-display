from app_server.types import RequestHandlerInterface
from importlib.resources import files
from app_storage.storage import storage

STATIC = files("static")


def get_spa(handler: RequestHandlerInterface, query):
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/html")
    handler.end_headers()
    handler.wfile.write(STATIC.joinpath("index.html").read_bytes())
