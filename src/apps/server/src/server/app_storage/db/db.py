from art_library.artwork import ArtworkNew
from art_library.artist import ArtistNew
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
        return self.sql.execute_one(
            "v2/events/select_type", [{"event_type": event_type}], True
        )
        # return self.sql.execute_many(
        #     [("v2/events/select_type", lambda _: [{"event_type": event_type}], True)]
        # )["v2/events/select_type"][0]

    def save_source(self, metadata: dict) -> None:
        self.sql.execute_one(
            "v2/sources/insert",
            [metadata],
            None,
        )

    def get_image_details(self, image_id: str) -> list[dict] | None:
        return self.sql.execute_one("image/details", [{"image_id": image_id}], True)

    def save_artist(
        self,
        n: ArtistNew,
        # full_name: str, source_code: str, source_artist_id: str | None
    ) -> str:
        a = self.sql.execute_one(
            "v2/artists/insert", [{"full_name": n.full_name}], True
        )
        assert a
        a = a[0]
        assert a
        artist_id = a["artist_id"]

        self.sql.execute_one(
            "v2/artist_source_assoc/insert",
            [
                {
                    "source_code": n.source_code,
                    "artist_id": artist_id,
                    "source_artist_id": n.source_artist_id,
                }
            ],
            None,
        )
        return artist_id

    def save_event(self, event_type: str, details: Any):
        details_sanitized = json.dumps(details)
        return self.sql.execute_many(
            [
                (
                    "v2/events/insert",
                    lambda _: [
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
            [("image/of_source", lambda _: [{"source_code": source_code}], True)]
        )["image/of_source"][0]

    def save_image(self, artwork: ArtworkNew) -> str:
        print("s2", self.save_image2(artwork))
        o = self.sql.execute_many(
            [("object/insert", lambda _: [dict(artwork.to_objects_table())], True)]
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
                    lambda _: image_insert_params,
                    True,
                )
            ]
        )
        i = i["image/insert"][0]
        assert i, "Image db creation required"
        assert len(i) == 1, "Image creation shall return only one record"
        image_id = i[0]["image_id"]

        return image_id

    def save_image2(self, artwork: ArtworkNew) -> str:
        result = self.sql.execute_many(
            [
                (
                    "v2/objects/insert",
                    lambda _: [dict(artwork.to_objects_table())],
                    True,
                ),
                (
                    "v2/artworks/insert",
                    lambda _: [artwork.to_artworks_table()],
                    True,
                ),
                (
                    "v2/artwork_object_assoc/insert",
                    lambda r: [
                        {
                            "artwork_id": r["v2/artworks/insert"][0][0]["artwork_id"],
                            "object_id": r["v2/objects/insert"][0][0]["object_id"],
                        }
                    ],
                    True,
                ),
                (
                    "v2/artwork_source_assoc/insert",
                    lambda r: [
                        {
                            "artwork_id": r["v2/artworks/insert"][0][0]["artwork_id"],
                            **artwork.to_artwork_source_assoc_table(),
                        }
                    ],
                    True,
                ),
                (
                    "v2/artwork_artist_assoc/insert",
                    lambda r: [
                        {
                            "artwork_id": r["v2/artworks/insert"][0][0]["artwork_id"],
                            **artwork.to_artwork_artist_assoc_table(),
                        }
                    ],
                    True,
                ),
            ]
        )
        return result["v2/artworks/insert"][0][0]["artwork_id"]
