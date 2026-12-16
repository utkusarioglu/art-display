from app_storage.storage import storage
from app_types.http import RequestHandlerInterface
import json


def get_art_details(handler: RequestHandlerInterface, query):
    resolution = "100x80"
    url = f"https://placehold.co/{resolution}"
    id = query.get("id", "no-id")
    payload = {
        "id": id,
        "title": "Some work",
        "artist": "Some artist",
        "description": "this is a work",
        "url": url,
        "dates": {
            "start": 1820,
            "end": 1899,
        },
        "sourceUrl": "https://www.utkusarioglu.com",
    }
    storage.log_entry("art/details", {"id": id})
    payload = json.dumps(payload).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.end_headers()
    handler.wfile.write(payload)
