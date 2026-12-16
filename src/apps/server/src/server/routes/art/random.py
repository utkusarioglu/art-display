from app_storage.storage import storage
from app_types.http import RequestHandlerInterface
from app_types.artwork import ArtworkDetailsSchema
from app_config.config import config
import json
import requests
import random

#   const url = new URL("https://picsum.photos/v2/list");
#   url.searchParams.append("limit", "100");
#   const index = Math.floor(response.length * Math.random());
#   const artwork = response[index];


#   return {
#     request: {
#       params: undefined,
#       url,
#       response,
#     },
#     title: undefined,
#     artist: artwork.author,
#     origin: undefined,
#     description: undefined,
#     infoUrl: artwork.url,
#     dates: undefined,
#     url: artwork.download_url,
#   };
def picsum():
    try:
        url = "https://picsum.photos/v2/list"
        response = requests.get(url)
        data = response.json()
        index = random.randint(0, len(data))
        artwork = data[index]
        id = artwork.get("author", "---").replace(" ", "-")
        host = config.get_host_ip_port()
        return ArtworkDetailsSchema(
            url=artwork.get("download_url", "fff"),
            artist=artwork.get("author"),
            title="None",
            origin="None",
            description="None",
            detailsUrl=f"{host}/details/{id}",
            id=id,
        )
    except:
        print(data)


def get_art_random(handler: RequestHandlerInterface, query):
    resolution = "x".join(query.get("screen-size", ["100", "101"]))
    artwork = picsum()
    storage.log_entry("art/random", {"url": "something"})
    storage.insert_object("image/jpeg", 4)
    payload = json.dumps(artwork).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
