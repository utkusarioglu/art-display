from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from importlib.resources import files
import os
from app_config.config import config

STATIC = files("static")


def get_app_pull(handler: RequestHandlerInterface, query):
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    payload = "OK".encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
    os._exit(42)


# # TODO
# def post_pull_config(handler: RequestHandlerInterface, query):
#     print(query)
#     file = query["file"][0]
#     config = STATIC.joinpath(file)
#     print(config)
#     storage.save_event(
#         "server/response",
#         path=handler.path,
#         client=handler.get_client(),
#     )
#     payload = "CONFIG".encode("utf-8")
#     handler.send_response(200)
#     handler.add_cors_headers()
#     handler.send_header("Content-Type", "text/plain")
#     handler.end_headers()
#     handler.wfile.write(payload)
