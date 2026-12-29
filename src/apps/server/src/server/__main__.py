import contextlib

LOG_FILE = "art.log"
log = open(LOG_FILE, "a", buffering=1)

contextlib.redirect_stdout(log).__enter__()
contextlib.redirect_stderr(log).__enter__()

from app_config.config import config
from app_server.server import serve_forever
from app_storage.storage import storage
from app_display.mouse import mouse
from app_display.browser import browser
import sqlite3

if __name__ == "__main__":
    storage.save_event(
        "runtime/startup",
        host=config.get_host_ip_port(),
    )
    print(f"ALL LOGS FORWARDED TO {LOG_FILE}")
    print(f"SQLITE VERSION: {sqlite3.sqlite_version}")
    print("CONFIG:\n", config.get_report())
    if config.get_start_firefox():
        browser.start()
    if config.get_start_mouse_move():
        mouse.start()
    serve_forever(config)
