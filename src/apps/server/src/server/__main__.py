from app_config.config import config
from app_server.server import serve_forever
from app_storage.storage import storage

if __name__ == "__main__":
    print("h")
    storage.save_event(
        "runtime/startup",
        host=config.get_host_ip_port(),
    )
    serve_forever(config)
