from http.server import ThreadingHTTPServer
from app_config.config import AppConfig, config
from app_server.handler import HttpHandler
from app_storage.storage import storage
from app_display.browser import browser
from app_display.mouse import mouse
from app_logger import logger


def serve_forever(config: AppConfig):
    host_port = config.get_server_host_port()
    server = ThreadingHTTPServer(host_port, HttpHandler)

    logger.info("App server starting", extra={"hostPort": host_port})
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("App server starting", extra={"hostPort": host_port})
        if config.get_start_firefox():
            browser.stop()
        if config.get_start_mouse_move():
            mouse.stop()
        logger.info("Closed.", extra={"hostPort": host_port})
