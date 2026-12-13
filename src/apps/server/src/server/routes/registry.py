from app_types.dataclasses import HtmlResponse
from app_types.http import RouteSpecDict
from app_storage.storage import storage
from importlib.resources import files

# static = files("src").joinpath("static")
static = files("static")


def get_index():
    return static.joinpath("index.html").read_bytes()


def get_spa(query):
    return HtmlResponse(static.joinpath("index.html").read_bytes(), 200)


def get_status(query) -> HtmlResponse:
    db = storage.do_dummy()
    d = [v.to_dict() for v in db]
    return HtmlResponse(d, 200)


ROUTES: RouteSpecDict = {
    "/": {
        "GET": get_spa,
    },
    "/dummy": {
        "GET": get_status,
    },
    "/single": {
        "GET": get_status,
        "POST": get_status,
    },
}
