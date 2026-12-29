import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "vendor"))

from app_config.config import config
from app_server.server import serve_forever
from app_storage.storage import storage
import sqlite3

if __name__ == "__main__":
    storage.save_event(
        "runtime/startup",
        host=config.get_host_ip_port(),
    )
    print("SQLITE VERSION", sqlite3.sqlite_version)
    serve_forever(config)
