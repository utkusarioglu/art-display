from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from app_display.browser import browser


def get_display(handler: RequestHandlerInterface, query):
    display = query["status"][0]
    match display:
        case "start":
            print("start firefox")
            browser.start()
        case "stop":
            print("stop firefox")
            browser.stop()
        case _:
            print(f"Query not understood:", query)
            handler.send_response(422)
            handler.add_cors_headers()
            handler.end_headers()
            return

    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.end_headers()


# def get_firefox_stop(handler: RequestHandlerInterface, query):
#     storage.save_event(
#         "server/response",
#         path=handler.path,
#         client=handler.get_client(),
#     )
#     handler.send_response(200)
#     handler.add_cors_headers()
#     handler.end_headers()
