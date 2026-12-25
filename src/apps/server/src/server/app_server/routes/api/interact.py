from app_server.types import RequestHandlerInterface
from app_storage.storage import storage


def get_interact(handler: RequestHandlerInterface, query):
    interact_type = query["interact-type"][0]
    artwork_id = query["artwork-id"][0]
    print("interact", interact_type, artwork_id)
    storage.save_event(
        "interact",
        client=handler.get_client(),
        interact_type=interact_type,
        artwork_id=artwork_id,
    )
    payload = "PULL_RESTART".encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
