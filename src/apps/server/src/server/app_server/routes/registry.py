from app_server.types import RouteSpecDict
from app_server.routes.object.object import get_object
from app_server.routes.art.random import get_art_random
from app_server.routes.art.details import get_art_details
from app_server.routes.sql.sql import get_sql, get_sql_examples
from app_server.routes.spa.spa import get_spa
from app_server.routes.get.pyz import get_pyz
from app_server.routes.get.get import get_sh
from app_config.config import config

ENABLE_SQL_ROUTES = config.get_enable_sql_routes()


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
    **(
        {
            "/sql": {
                "GET": get_sql,
            },
            "/sql/examples": {"GET": get_sql_examples},
        }
        if ENABLE_SQL_ROUTES
        else {}
    ),
}
