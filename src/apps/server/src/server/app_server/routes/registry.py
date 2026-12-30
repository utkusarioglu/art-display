from app_server.types import RouteSpecDict
from app_server.routes.object.object import get_object
from app_server.routes.art.random import get_art_random
from app_server.routes.art.details import get_art_details
from app_server.routes.sql.sql import get_sql_query, get_sql_examples
from app_server.routes.spa.spa import get_static
from app_server.routes.app.local import get_install_app
from app_server.routes.app.sys import (
    get_app_pull_restart,
    get_app_restart,
)
from app_server.routes.app.static import get_install
from app_server.routes.sys.sys import get_reboot, get_shutdown
from app_server.routes.app.config import get_app_config, post_app_config
from app_config.config import config
from app_server.routes.api.interact import get_interact
from app_server.routes.api.stats import get_stats
from app_server.routes.api.log import get_log
from app_server.routes.api.display.firefox import get_firefox_start, get_firefox_stop
from app_server.routes.api.display.mouse import get_mouse_start, get_mouse_stop

ENABLE_SQL_ROUTES = config.get_enable_sql_routes()
ENABLE_SYS_ROUTES = config.get_enable_sys_routes()
ENABLE_APP_ROUTES = config.get_enable_app_routes()


ROUTES: RouteSpecDict = {
    "*": {
        "GET": get_static,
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
    "/api/interact": {
        "GET": get_interact,
    },
    "/api/stats": {"GET": get_stats},
    **(
        {
            "/install": {
                "GET": get_install,
            },
            "/install/app": {
                "GET": get_install_app,
            },
            "/app/pull-restart": {
                "GET": get_app_pull_restart,
            },
            "/app/restart": {
                "GET": get_app_restart,
            },
            "/api/app/config": {
                "GET": get_app_config,
                "POST": post_app_config,
            },
            "/api/app/log": {
                "GET": get_log,
            },
            "/api/app/display/start": {
                "GET": get_firefox_start,
            },
            "/api/app/display/stop": {
                "GET": get_firefox_stop,
            },
            "/api/app/mouse/start": {
                "GET": get_mouse_start,
            },
            "/api/app/mouse/stop": {
                "GET": get_mouse_stop,
            },
        }
        if ENABLE_APP_ROUTES
        else {}
    ),
    **(
        {
            "/sys/reboot": {
                "GET": get_reboot,
            },
            "/sys/shutdown": {
                "GET": get_shutdown,
            },
        }
        if ENABLE_SYS_ROUTES
        else {}
    ),
    **(
        {
            "/api/sql": {
                "GET": get_sql_examples,
            },
            "/api/sql/query": {
                "GET": get_sql_query,
            },
        }
        if ENABLE_SQL_ROUTES
        else {}
    ),
}
