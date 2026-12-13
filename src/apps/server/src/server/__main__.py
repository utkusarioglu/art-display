from app_config.config import config
from app_server.server import serve_forever

if __name__ == "__main__":
    serve_forever(config)
