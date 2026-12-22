from app_server.types import RouteSpecDict
from app_server.routes.object.object import get_object
from app_server.routes.art.random import get_art_random
from app_server.routes.art.details import get_art_details
from app_server.routes.sql.sql import (
    get_sql_all_object,
    get_sql_all_events,
    get_sql_all_image,
    get_sql_all_view,
)
from app_server.routes.spa.spa import get_spa
from app_server.routes.get.pyz import get_pyz
from app_server.routes.get.get import get_sh

ROUTES: RouteSpecDict = {
    "*": {
        "GET": get_spa,
    },
    "/object": {
        "GET": get_object,
    },
    "/get": {
        "GET": get_sh,
    },
    "/get/pyz": {
        "GET": get_pyz,
    },
    "/api/art/random": {
        "GET": get_art_random,
    },
    "/api/art/details": {
        "GET": get_art_details,
    },
    "/api/sql/view/all": {
        "GET": get_sql_all_view,
    },
    "/api/sql/image/all": {
        "GET": get_sql_all_image,
    },
    "/api/sql/object/all": {
        "GET": get_sql_all_object,
    },
    "/api/sql/events/all": {
        "GET": get_sql_all_events,
    },
}
