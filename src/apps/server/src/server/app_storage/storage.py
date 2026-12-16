from app_config.config import config, AppConfig
import json
from typing import Union
from app_storage.db import Db
from app_storage.object_store import ObjectStore
import mimetypes


class Storage:
    def __init__(self, config: AppConfig) -> None:
        self.images_path = config.get_objects_path()
        self.db = Db()
        self.store = ObjectStore()

    def log_entry(self, event: str, details: Union[str, dict]):
        if isinstance(details, dict):
            details = json.dumps(details)
        self.db.execute(
            "log/insert",
            [
                {
                    "event": event,
                    "details": details,
                },
            ],
        )

    def get_all_object(self):
        return self.db.fetch_all_dict("object/all")

    def get_all_logs(self):
        return self.db.fetch_all_dict("log/all")

    def get_image_details(self, image_id: str):
        return self.db.execute("image/details", [{"image_id": image_id}], True)

    def save_image(self, artwork, image):
        extname = mimetypes.guess_extension(image["content_type"])
        assert extname, "Extname shall be determined"

        hash = self.store.object_hash(image["content"])

        o = self.db.execute(
            "object/insert",
            [
                {
                    "content_type": image["content_type"],
                    "size": len(image["content"]),
                    "extname": extname,
                    "hash": hash,
                }
            ],
            True,
        )
        assert o, "Db call should have returned a fetchall"
        assert len(o) == 1, "should have returned a single row"

        object_id = o[0]["object_id"]
        assert object_id, "Object id required"

        i = self.db.execute(
            "image/insert",
            [
                {
                    "object_id": object_id,
                    "download_url": artwork["download_url"],
                    "source_url": artwork["source_url"],
                    "artist": artwork["artist"],
                    "title": artwork["title"],
                    "description": artwork["description"],
                    "start_date": artwork["start_date"],
                    "completion_date": artwork["completion_date"],
                    "width": artwork["width"],
                    "height": artwork["height"],
                    "current_location": artwork["current_location"],
                }
            ],
            True,
        )
        assert i, "Image db creation required"
        assert len(i) == 1, "Image creation shall return only one record"
        image_id = i[0]["image_id"]

        object_key = f"{hash}{extname}"
        self.store.save(object_key, image["content"])
        return {"object_key": object_key, "image_id": image_id}

    def get_image(self, key: str) -> bytes:
        return self.store.read(key)


storage = Storage(config)
