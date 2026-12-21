from app_server.types import RequestHandlerInterface
from importlib.resources import files

spa = files("static")


def get_spa(handler: RequestHandlerInterface, query):
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/html")
    handler.end_headers()
    handler.wfile.write(spa.joinpath("index.html").read_bytes())
