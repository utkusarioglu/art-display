from http.server import ThreadingHTTPServer
from app_config.config import AppConfig, config
from app_server.handler import HttpHandler
from app_storage.storage import storage
from app_display.browser import browser


def serve_forever(config: AppConfig):
    host_port = config.get_server_host_port()
    server = ThreadingHTTPServer(host_port, HttpHandler)

    print(f"Starting on {host_port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Closing…")
        storage.save_event("runtime/shutdown")
        browser.stop()
        print("Done.")
