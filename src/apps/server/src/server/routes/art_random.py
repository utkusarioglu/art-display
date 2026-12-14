from app_types.http import RequestHandlerInterface
from app_types.artwork import ArtworkDetailsSchema
from app_config.config import config
import json
import requests
import random

detail_domain = config.get_detail_domain()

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
    url = "https://picsum.photos/v2/list"
    response = requests.get(url)
    data = response.json()
    index = random.randint(0, len(data))
    artwork = data[index]
    id = artwork.get("author", "---").replace(" ", "-")
    ip = config.get_host_ip()
    return ArtworkDetailsSchema(
        url=artwork.get("download_url", "fff"),
        artist=artwork.get("author"),
        title="None",
        origin="None",
        description="None",
        detailsUrl=f"http://{ip}/details/{id}",
        id=id,
    )


def get_art_random(handler: RequestHandlerInterface, query):
    resolution = "x".join(query.get("screen-size", ["100", "101"]))
    # url = f"https://placehold.co/{resolution}"
    # artwork = ArtworkDetailsSchema(
    #     url=url,
    #     artist="None",
    #     title="None2",
    #     origin="yea",
    #     description="more yea",
    #     infoUrl=f"{detail_domain}/api/art/description?id={resolution}",
    # )
    artwork = picsum()
    payload = json.dumps(artwork).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
