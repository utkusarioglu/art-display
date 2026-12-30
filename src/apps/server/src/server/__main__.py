# import contextlib
from app_logger import logger
from app_config.config import config
from app_server.server import serve_forever
from app_display.mouse import mouse
from app_display.browser import browser
import sqlite3

if __name__ == "__main__":
    logger.info(
        "starting",
        extra={
            "sqlite": sqlite3.sqlite_version,
            "config": config.get_report(),
            "host": config.get_host_ip_port(),
        },
    )
    if config.get_start_firefox():
        browser.start()
    if config.get_start_mouse_move():
        mouse.start()
    serve_forever(config)
