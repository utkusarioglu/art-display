from app_storage.storage import storage
from app_types.http import RequestHandlerInterface
import json
from app_config.config import config

host = config.get_host_ip_port()


def get_art_details(handler: RequestHandlerInterface, query):
    image_id = query.get("image_id")[0]
    assert image_id, "Image id required"

    rows = storage.get_image_details(image_id)
    assert rows, "Image details must exist"
    assert len(rows) == 1, "Only one image detail should return"

    payload = rows[0]
    hash = payload["hash"]
    extname = payload["extname"]
    object_key = f"{hash}{extname}"
    payload = {
        **payload,
        "image_id": image_id,
        "object_key": object_key,
        "image_url": f"{host}/object?key={object_key}",
    }
    storage.log_entry("art/details", {"image_id": image_id})
    payload = json.dumps(payload).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.end_headers()
    handler.wfile.write(payload)
