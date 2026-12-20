from art_library.artwork import ArtworkNew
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

    def get_all_object(self):
        return self.db.fetch_all_dict("object/all")

    def get_all_logs(self):
        return self.db.fetch_all_dict("log/all")

    def get_all_image_details(self):
        return self.db.fetch_all_dict("image/all")

    def get_all_views(self):
        return self.db.fetch_all_dict("view/all")

    def get_image_details(self, image_id: str):
        return self.db.execute("image/details", [{"image_id": image_id}], True)

    def get_image_of_source(self, source_code: str):
        return self.db.execute("image/of_source", [{"source_code": source_code}], True)

    def save_image(self, artwork: ArtworkNew) -> str:
        o = self.db.execute(
            "object/insert",
            [dict(artwork.to_object_store())],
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
                    **artwork.to_image_table(),
                }
            ],
            True,
        )
        assert i, "Image db creation required"
        assert len(i) == 1, "Image creation shall return only one record"
        image_id = i[0]["image_id"]

        self.store.save(artwork.object_key, artwork.image)
        return image_id
        # return ArtworkSaved(object_key=artwork.object_key)
        # return {
        #     "artwork": artwork,
        #     "object_key": artwork.object_key,
        #     "image_id": image_id,
        # }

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

    def log_view(self, image_id: str, client: str):
        self.db.execute("view/insert", [{"image_id": image_id, "client": client}])

    def get_object(self, key: str) -> bytes:
        return self.store.read(key)


storage = Storage(config)
