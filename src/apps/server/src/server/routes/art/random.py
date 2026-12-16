from app_storage.storage import storage
from app_types.http import RequestHandlerInterface
from app_config.config import config
import json
import requests
import random

host = config.get_host_ip_port()


def picsum():
    try:
        url = "https://picsum.photos/v2/list"
        response = requests.get(url)
        data = response.json()
        index = random.randint(0, len(data))
        artwork = data[index]

        download_url = artwork.get("download_url")
        assert download_url, "Source url is required"

        return {
            "download_url": download_url,
            "source_url": artwork.get("url"),
            "artist": artwork.get("author"),
            "title": None,
            "origin": None,
            "description": None,
            "start_date": None,
            "completion_date": None,
            "width": artwork.get("width"),
            "height": artwork.get("height"),
            "current_location": None,
        }
    except:
        print(data, len(data), index, artwork)


def get_new_image():
    artwork = picsum()
    assert artwork, "artwork required"

    img = requests.get(artwork["download_url"])
    content_type = img.headers.get("Content-Type")
    assert content_type, "content type required"
    image = {
        "content_type": content_type,
        "content": img.content,
    }
    return (artwork, image)


def get_art_random(handler: RequestHandlerInterface, query):
    success = False
    try_no = 1
    while not success:
        try:
            print("try", try_no)
            try_no += 1
            (
                artwork,
                image,
            ) = get_new_image()
            saved = storage.save_image(artwork, image)
            storage.log_entry("art/random", saved)
            success = True
        except:
            pass

    image_id = saved["image_id"]
    object_key = saved["object_key"]
    full_artwork = {
        **artwork,
        "details_url": f"{host}/details/{image_id}",
        "image_id": saved["image_id"],
        "image_url": f"{host}/object?key={object_key}",
    }
    payload = json.dumps(full_artwork).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
