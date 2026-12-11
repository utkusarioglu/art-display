from app_types.dataclasses import HtmlResponse
from app_types.http import RouteSpecDict


def get_status(query) -> HtmlResponse:
    return HtmlResponse(query, 200)


ROUTES: RouteSpecDict = {
    "/": {
        "GET": get_status,
    },
    "/single": {
        "GET": get_status,
        "POST": get_status,
    },
}
