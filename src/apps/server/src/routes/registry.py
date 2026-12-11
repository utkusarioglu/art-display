from app_types.dataclasses import HtmlResponse
from app_types.http import RouteSpecDict
from app_storage.storage import storage
from dataclasses import asdict


def get_status(query) -> HtmlResponse:
    db = storage.do_dummy()
    d = [v.to_dict() for v in db]
    return HtmlResponse(d, 200)


ROUTES: RouteSpecDict = {
    "/dummy": {
        "GET": get_status,
    },
    "/single": {
        "GET": get_status,
        "POST": get_status,
    },
}
