from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from importlib.resources import files
import subprocess
import sys
from app_config.config import config


def get_app_pull(handler: RequestHandlerInterface, query):
    # storage.save_event(
    #     "server/response",
    #     path=handler.path,
    #     client=handler.get_client(),
    # )
    host_ip = handler.get_client().split(":")[0]
    print(host_ip)
    subprocess.Popen(
        ["bash", "-c", f"curl -fsSL http://{host_ip}:5000/app | bash"],
        start_new_session=True,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    handler.send_response(201)
    handler.add_cors_headers()
    # handler.send_header("Content-Type", "application/octet-stream")
    handler.end_headers()
    sys.exit(0)
    # handler.wfile.write(spa.joinpath("get.sh").read_bytes())
