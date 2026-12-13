from http.server import ThreadingHTTPServer
from app_config.config import AppConfig
from app_server.handler import Handler


def serve_forever(config: AppConfig):
    host_port = config.get_server_host_port()
    server = ThreadingHTTPServer(host_port, Handler)

    print(f"Starting on {host_port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Closing…")
