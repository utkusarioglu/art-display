from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from app_display.mouse import mouse
from app_logger import logger


def get_mouse(handler: RequestHandlerInterface, query):
    display = query["req"][0]
    match display:
        case "start":
            logger.info("Start mouse move")
            mouse.start()
        case "stop":
            logger.info("stop mouse move")
            mouse.stop()
        case _:
            logger.error("Query not understood", extra={"query": query})
            handler.send_response(422)
            handler.add_cors_headers()
            handler.end_headers()
            return

    handler.send_response(200)
    handler.add_cors_headers()
    handler.end_headers()
