from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from app_config.config import config
import json
from art_library.library import ArtLibrary
import time
from app_logger import logger

HOST = config.get_host_ip_port()


def parse_screen_size(query) -> tuple[int, int]:
    ss = query.get("screen-size", ["0", "0"])
    return (int(ss[0]), int(ss[1]))


def get_art_random(handler: RequestHandlerInterface, query):
    screen_size = parse_screen_size(query)
    success = False
    try_no = 1
    while not success:
        try:
            if try_no > 1:
                time.sleep(1)
            try_no += 1
            artwork = ArtLibrary().get_random_work(
                {"screen_size": screen_size},
            )
            success = True
        except Exception as e:
            logger.error(
                "Random art retrieve fail",
                extra={
                    "path": handler.path,
                    "client": handler.get_client(),
                    "image_id": artwork.artwork_client.artwork_id,
                    "try_no": try_no,
                    "error": e,
                },
            )

    payload = json.dumps(artwork.to_client(HOST)).encode("utf-8")
    logger.info(
        "Server response",
        extra={
            "path": handler.path,
            "client": handler.get_client(),
            "image_id": artwork.artwork_client.artwork_id,
            "try_no": try_no,
        },
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
