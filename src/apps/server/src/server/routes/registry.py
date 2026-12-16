from app_types.http import RouteSpecDict
from routes.object.object import get_object
from routes.art.random import get_art_random
from routes.art.details import get_art_details
from routes.sql.object import get_sql_all_object
from routes.sql.logs import get_sql_all_logs
from routes.spa.spa import get_spa

ROUTES: RouteSpecDict = {
    "*": {
        "GET": get_spa,
    },
    "/object": {
        "GET": get_object,
    },
    "/api/art/random": {
        "GET": get_art_random,
    },
    "/api/art/details": {
        "GET": get_art_details,
    },
    "/api/sql/object/all": {
        "GET": get_sql_all_object,
    },
    "/api/sql/logs/all": {
        "GET": get_sql_all_logs,
    },
}
