from http.server import ThreadingHTTPServer
from config import ConfigReader
from app_server.handler import Handler


def serve_forever(config: ConfigReader):
    host_port = config.get_server_host_port()
    server = ThreadingHTTPServer(host_port, Handler)

    print(f"Starting on {host_port}")
    server.serve_forever()
