from art_library.artwork import ArtworkNew
import json
from typing import Any
from app_storage.db.sql.sql import Sql


class Db:
    def __init__(self) -> None:
        self.sql = Sql()

    def get_all_object(self):
        return self.sql.execute_one("object/all", None, True)

    def get_all_events(self):
        return self.sql.execute_one("v2/events/all", None, True)

    def get_all_image_details(self):
        return self.sql.execute_one("image/all", None, True)

    def get_all_of_event_type(self, event_type):
        return self.sql.execute_many(
            [("v2/events/select_type", [{"event_type": event_type}], True)]
        )["v2/events/select_type"][0]

    def get_image_details(self, image_id: str) -> list[dict] | None:
        return self.sql.execute_one("image/details", [{"image_id": image_id}], True)

    def save_event(self, event_type: str, details: Any):
        details_sanitized = json.dumps(details)
        return self.sql.execute_many(
            [
                (
                    "v2/events/insert",
                    [
                        {
                            "event_type": event_type,
                            "details": details_sanitized,
                        }
                    ],
                    None,
                )
            ]
        )["v2/events/insert"][0]

    def get_image_of_source(self, source_code: str):
        return self.sql.execute_many(
            [("image/of_source", [{"source_code": source_code}], True)]
        )["image/of_source"][0]

    def save_image(self, artwork: ArtworkNew) -> str:
        o = self.sql.execute_many(
            [("object/insert", [dict(artwork.to_object_store())], True)]
        )
        o = o["object/insert"][0]
        assert o, "Db call should have returned a fetchall"
        assert len(o) == 1, "should have returned a single row"

        object_id = o[0]["object_id"]
        assert object_id, "Object id required"

        image_insert_params = [
            {
                "object_id": object_id,
                **artwork.to_image_table(),
            }
        ]
        i = self.sql.execute_many(
            [
                (
                    "image/insert",
                    image_insert_params,
                    True,
                )
            ]
        )
        i = i["image/insert"][0]
        assert i, "Image db creation required"
        assert len(i) == 1, "Image creation shall return only one record"
        image_id = i[0]["image_id"]

        return image_id
