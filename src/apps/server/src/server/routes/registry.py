from app_types.http import RouteSpecDict, RequestHandlerInterface
from app_storage.storage import storage
from importlib.resources import files
from routes.image import get_image
from routes.art_random import get_art_random
import json

static = files("static")


def get_spa(handler: RequestHandlerInterface, query):
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/html")
    handler.end_headers()
    handler.wfile.write(static.joinpath("index.html").read_bytes())


def get_status(handler: RequestHandlerInterface, query):
    db = storage.do_dummy()
    d = [v.to_dict() for v in db]
    handler.send_response(200)
    handler.wfile.write(json.dumps(d).encode("utf-8"))


def get_details(handler: RequestHandlerInterface, query):
    print("get details", query)
    payload = {
        "id": query.get("id", "no-id"),
        "infoUrl": "https://www.utkusarioglu.com",
    }
    payload = json.dumps(payload).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.end_headers()
    handler.wfile.write(payload)


ROUTES: RouteSpecDict = {
    "*": {
        "GET": get_spa,
    },
    "/image": {
        "GET": get_image,
    },
    "/api/art/random": {
        "GET": get_art_random,
    },
    "/api/art/details": {
        "GET": get_details,
    },
    # "/dummy": {
    #     "GET": get_status,
    # },
    # "/single": {
    #     "GET": get_status,
    #     "POST": get_status,
    # },
}
