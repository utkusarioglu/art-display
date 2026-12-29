from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from app_display.mouse import mouse


def get_mouse_start(handler: RequestHandlerInterface, query):
    print("mouse start")
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.end_headers()
    mouse.start()


def get_mouse_stop(handler: RequestHandlerInterface, query):
    print("mouse stop")
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.end_headers()
    mouse.stop()
