from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from app_display.browser import browser
from app_logger import logger


def get_display(handler: RequestHandlerInterface, query):
    display = query["req"][0]
    match display:
        case "start":
            logger.info("Firefox stop")
            browser.start()
        case "stop":
            logger.info("Firefox stop")
            browser.stop()
        case _:
            logger.error("Query not understood", extra={"query": query})
            handler.send_response(422)
            handler.add_cors_headers()
            handler.end_headers()
            return

    handler.send_response(200)
    handler.add_cors_headers()
    handler.end_headers()
