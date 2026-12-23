from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from importlib.resources import files
import os

spa = files("static")


def get_app_config(handler: RequestHandlerInterface, query):
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    with open("config.toml", "r") as f:
        payload = f.read().encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)


def post_app_config(handler: RequestHandlerInterface, query):
    body_text = handler.get_body_text()
    print("b", body_text)
    if body_text is not None:
        try:
            os.rename("config2.toml", "config2.old.toml")
        except:
            pass
        with open("config2.toml", "w") as f:
            f.write(body_text)
    handler.send_response(201)
    handler.add_cors_headers()
    # handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    # handler.wfile.write()
