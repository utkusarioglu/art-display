from app_server.types import RequestHandlerInterface
from importlib.resources import files
from app_storage.storage import storage

STATIC = files("static")


def get_static(handler: RequestHandlerInterface, query):
    try:
        storage.save_event(
            "server/response",
            path=handler.path,
            client=handler.get_client(),
        )
        if handler.path.startswith("/assets"):
            path = handler.path[1:]
        else:
            path = "index.html"
        resolved = STATIC.joinpath(path)

        if not resolved.is_file():
            handler.send_response(404)
            handler.add_cors_headers()
            handler.end_headers()
            return

        match str(resolved).split(".")[-1]:
            case "html":
                content_type = "text/html"
            case "js":
                content_type = "text/javascript"
            case "css":
                content_type = "text/css"
            case _:
                content_type = "application/octet-stream"

        handler.send_response(200)
        handler.add_cors_headers()
        handler.send_header("Content-Type", content_type)
        handler.end_headers()
        handler.wfile.write(resolved.read_bytes())
    except:
        handler.send_response(500)
        handler.add_cors_headers()
        handler.send_header("Content-Type", "text/html")
        handler.end_headers()
