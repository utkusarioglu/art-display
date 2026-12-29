from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from app_display.browser import browser


def get_firefox_start(handler: RequestHandlerInterface, query):
    print("start firefox")
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.end_headers()
    browser.start()


def get_firefox_stop(handler: RequestHandlerInterface, query):
    print("stop firefox")
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.end_headers()
    browser.stop()
