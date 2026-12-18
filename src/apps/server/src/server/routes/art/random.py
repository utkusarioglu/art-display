from app_storage.storage import storage
from app_types.http import RequestHandlerInterface
from app_types.artwork import ArtworkRandomToClient
from app_config.config import config
from dataclasses import asdict
import json
from routes.art.sources.picsum import Picsum
from routes.art.sources.art_search import ArtSearch
from routes.art.sources.wikiart import WikiArt
import time
import random

# wiki = WikiArt()
# wiki.get_updated_artists()
# wiki.get_artist_works("57726d7aedc2cb3880b478b9")
# wiki.print()


host = config.get_host_ip_port()
art_sources = config.get_art_sources()
art_source_weights = config.get_art_source_weights()


def get_new_image():
    source = random.choices(art_sources, art_source_weights)[0]
    match source:
        case "picsum":
            artwork = Picsum().get_one()
        case "art_search":
            artwork = ArtSearch().get_one()
        case "wikiart":
            artwork = WikiArt().get_one()
        case _:
            raise RuntimeError(f"No such source: {source}")
    assert artwork, "artwork required"
    return artwork


def get_art_random(handler: RequestHandlerInterface, query):
    success = False
    try_no = 1
    while not success:
        try:
            time.sleep(1)
            try_no += 1
            artwork = get_new_image()
            saved = storage.save_image(artwork)
            storage.log_entry("art/random", dict(saved))
            success = True
        except Exception as e:
            print("Fail:", try_no, e)

    image_id = saved["image_id"]
    object_key = saved["object_key"]
    full_artwork: ArtworkRandomToClient = {
        **artwork.to_client(),
        "image_id": image_id,
        "details_url": f"{host}/details/{image_id}",
        "image_url": f"{host}/object?key={object_key}",
    }
    payload = json.dumps(full_artwork).encode("utf-8")
    storage.log_view(image_id, handler.get_client())
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
