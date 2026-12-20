from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
import json
from app_config.config import config
from art_library.library import ArtLibrary

HOST = config.get_host_ip_port()


def get_art_details(handler: RequestHandlerInterface, query):
    image_id = query.get("image_id")[0]
    assert image_id, "Image id required"
    artwork = ArtLibrary().get_artwork_details(image_id)
    storage.log_entry("art/details", {"image_id": image_id})
    payload = json.dumps(artwork.to_client(HOST)).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.end_headers()
    handler.wfile.write(payload)
