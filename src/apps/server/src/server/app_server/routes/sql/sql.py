from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
import json


def get_sql_query(handler: RequestHandlerInterface, query):
    name = query.get("name", None)
    if not name:
        return get_sql_examples(handler, query)
    name = name[0]
    params = query.get("param", None)
    if params is None:
        parsed_params = None
    else:
        parsed_params = []
        for param in params:
            parsed_params.append(json.loads(param))

    result = storage.db.sql.execute_one(name, parsed_params, True)
    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
        name=name,
        params=params,
        parsed_params=parsed_params,
        query=query,
    )
    payload = json.dumps(result).encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)


# EXAMPLES = [
#     (
#         "All Artworks",
#         "/sql?name=v2/artwork/artworks/all",
#     ),
#     (
#         "Artwork and Artist details for <code>artwork_id = 1</code>",
#         '/sql?name=v2/artwork/artworks/artwork_n_artist_of_artwork_id&param={"artwork_id":1}',
#     ),
#     (
#         "All Events",
#         "/sql?name=v2/events/all",
#     ),
#     (
#         "All <code>artwork/random</code> events",
#         '/sql?name=v2/events/of_type&param={"event_type":"artwork/random"}',
#     ),
#     (
#         "All sqlite tables",
#         '/sql?name=v2/sqlite/of_type&param={"type":"table"}',
#     ),
#     (
#         "Everything about every artwork",
#         "/sql?name=v2/artwork/artworks/aggregate",
#     ),
#     (
#         "Everything about every artist",
#         "/sql?name=v2/artist/artists/aggregate",
#     ),
#     (
#         "Every collection",
#         "/sql?name=v2/collection/collections/v_agg",
#     ),
# ]

SQL = "/sql/query"

EXAMPLES = [
    {
        "title": "All Artworks",
        "href": f"{SQL}?name=v2/artwork/artworks/all",
    },
    {
        "title": "Artwork and Artist details for <code>artwork_id = 1</code>",
        "href": f'{SQL}?name=v2/artwork/artworks/artwork_n_artist_of_artwork_id&param={{"artwork_id":"1"}}',
    },
    {
        "title": "All Events",
        "href": f"{SQL}?name=v2/events/all",
    },
    {
        "title": "All <code>artwork/random</code> events",
        "href": f'{SQL}?name=v2/events/of_type&param={{"event_type":"artwork/random"}}',
    },
    {
        "title": "All sqlite tables",
        "href": f'/{SQL}?name=v2/sqlite/of_type&param={{"type":"table"}}',
    },
    {
        "title": "Everything about every artwork",
        "href": f"{SQL}?name=v2/artwork/artworks/aggregate",
    },
    {
        "title": "Everything about every artist",
        "href": f"{SQL}?name=v2/artist/artists/aggregate",
    },
    {
        "title": "Every collection",
        "href": f"{SQL}?name=v2/collection/collections/v_agg",
    },
]


# def __create_a(s: tuple[str, str]) -> str:
#     title = s[0]
#     url = escape(s[1])
#     return f"""<a href="{url}" target="_blank">
#         <div style="background-color: #ddd; margin-bottom: 1em; padding:0.5em 1em;">
#             <h3 style="margin: 0;">{title}</h3>
#             <code>{url}</code>
#         </div>
#     </a>"""


def get_sql_examples(handler: RequestHandlerInterface, query):
    # payload = "".join([__create_a(e) for e in EXAMPLES]).encode("utf-8")
    payload = json.dumps(EXAMPLES).encode("utf-8")

    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(payload)))
    handler.end_headers()
    handler.wfile.write(payload)
