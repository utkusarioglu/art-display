from art_library.artwork import ArtworkNew
from art_library.artist import ArtistNew
from art_library.collection import CollectionNew
from app_storage.db.sql.sql import Sql
from app_storage.db.init import INIT_SQL


class Db:
    def __init__(self) -> None:
        self.sql = Sql()
        self.__create_tables()

    def __create_tables(self):
        self.sql.execute_many(INIT_SQL)

    def get_object_of_key(self, key: str) -> dict:
        hash = key.split(".")[0]
        object = self.sql.execute_one(
            "v2/object/objects/of_hash",
            [{"hash": hash}],
            True,
        )
        assert object
        object = object[0]
        assert object
        return object

    def save_genre_list(self, names: list[str]) -> list[str]:
        normalized_names = [name.lower() for name in names]
        params = lambda _: [{"normalized_name": n} for n in normalized_names]
        result = self.sql.execute_many(
            [
                ("v2/genre/genres/insert", params, False),
                ("v2/genre/genres/of_normalized_name", params, True),
            ]
        )
        return [v["genre_id"] for v in result["v2/genre/genres/of_normalized_name"][0]]

    def get_all_object(self):
        return self.sql.execute_one("v2/object/objects/all", None, True)

    def get_all_events(self):
        return self.sql.execute_one("v2/events/all", None, True)

    def get_all_artwork_details(self):
        return self.sql.execute_one("v2/artwork/artworks/all", None, True)

    def get_all_of_event_type(self, event_type):
        return self.sql.execute_one(
            "v2/events/of_type", [{"event_type": event_type}], True
        )

    def save_source(self, metadata: dict) -> None:
        self.sql.execute_one("v2/source/sources/insert", [metadata], None)

    def get_artwork_n_artist(self, artwork_id: str) -> list[dict] | None:
        return self.sql.execute_one(
            "v2/artwork/artworks/artwork_n_artist_of_artwork_id",
            [{"artwork_id": artwork_id}],
            True,
        )

    def save_source_raw_data(self, raw_data: dict) -> str:
        result = self.sql.execute_one(
            "v2/source/source_raw_data/insert",
            [raw_data],
            True,
        )
        assert result, "Raw data insert cannot return None"
        return result[0]["source_raw_data_id"]

    def save_collection_list(self, a: list[CollectionNew]):
        result = self.sql.execute_many(
            [
                (
                    "v2/collection/collections/insert",
                    lambda _: [n.to_collections_table() for n in a],
                    True,
                ),
                (
                    "v2/collection/collection_artist_assoc/insert",
                    lambda r: [
                        {
                            **n.to_collection_artist_assoc_table(),
                            "collection_id": r["v2/collection/collections/insert"][0][
                                i
                            ]["collection_id"],
                        }
                        for i, n in enumerate(a)
                    ],
                    None,
                ),
                # (
                #     "v2/source/source_meta/insert",
                #     lambda r: [
                #     ],
                # None,
                # ),
            ]
        )

    def save_artist(
        self,
        n: ArtistNew,
    ) -> str:
        result = self.sql.execute_many(
            [
                (
                    "v2/artist/artists/insert",
                    lambda _: [n.to_artists_table()],
                    True,
                ),
                (
                    "v2/source/source_raw_data/insert",
                    lambda _: [n.to_source_raw_data_table()],
                    True,
                ),
                (
                    "v2/artist/artist_source_raw_data_assoc/insert",
                    lambda r: [
                        {
                            "artist_id": r["v2/artist/artists/insert"][0][0][
                                "artist_id"
                            ],
                            "source_raw_data_id": r["v2/source/source_raw_data/insert"][
                                0
                            ][0]["source_raw_data_id"],
                        }
                    ],
                    True,
                ),
                (
                    "v2/artist/artist_source_assoc/insert",
                    lambda r: [
                        {
                            "artist_id": r["v2/artist/artists/insert"][0][0][
                                "artist_id"
                            ],
                            **n.to_artist_source_assoc_table(),
                        }
                    ],
                    True,
                ),
            ]
        )
        return result["v2/artist/artists/insert"][0][0]["artist_id"]

    def save_event(self, event_type: str, details: bytes):
        return self.sql.execute_one(
            "v2/events/insert",
            [{"event_type": event_type, "details": details}],
            None,
        )

    def get_artwork_of_source(self, source_code: str):
        return self.sql.execute_one(
            "v2/artwork/artworks/of_source", [{"source_code": source_code}], True
        )

    def get_artwork_references(self, artwork_id: str):
        return self.sql.execute_one(
            "v2/reference/references/of_artwork_id",
            [{"artwork_id": artwork_id}],
            True,
        )

    def save_artwork(self, artwork: ArtworkNew) -> str:
        genre_ids = self.save_genre_list(artwork.genres)
        result = self.sql.execute_many(
            [
                (
                    "v2/source/source_raw_data/insert",
                    lambda _: [artwork.to_source_raw_data_table()],
                    True,
                ),
                (
                    "v2/object/objects/insert",
                    lambda _: [dict(artwork.to_objects_table())],
                    True,
                ),
                (
                    "v2/artwork/artworks/insert",
                    lambda _: [artwork.to_artworks_table()],
                    True,
                ),
                ("v2/genre/genres/insert", lambda _: artwork.to_genres_table(), True),
                (
                    "v2/artwork/artwork_genre_assoc/insert",
                    lambda r: [
                        {
                            "genre_id": g["genre_id"],
                            "artwork_id": r["v2/artwork/artworks/insert"][0][0][
                                "artwork_id"
                            ],
                        }
                        for g in r["v2/genre/genres/insert"][0]
                    ],
                    None,
                ),
                (
                    "v2/artwork/artwork_source_raw_data_assoc/insert",
                    lambda r: [
                        {
                            "artwork_id": r["v2/artwork/artworks/insert"][0][0][
                                "artwork_id"
                            ],
                            "source_raw_data_id": r["v2/source/source_raw_data/insert"][
                                0
                            ][0]["source_raw_data_id"],
                        }
                    ],
                    True,
                ),
                (
                    "v2/artwork/artwork_object_assoc/insert",
                    lambda r: [
                        {
                            "artwork_id": r["v2/artwork/artworks/insert"][0][0][
                                "artwork_id"
                            ],
                            "object_id": r["v2/object/objects/insert"][0][0][
                                "object_id"
                            ],
                        }
                    ],
                    True,
                ),
                (
                    "v2/source/source_meta/insert",
                    lambda _: [artwork.to_source_meta_table()],
                    True,
                ),
                (
                    "v2/artwork/artwork_source_meta_assoc/insert",
                    lambda r: [
                        {
                            "artwork_id": r["v2/artwork/artworks/insert"][0][0][
                                "artwork_id"
                            ],
                            "source_meta_id": r["v2/source/source_meta/insert"][0][0][
                                "source_meta_id"
                            ],
                        }
                    ],
                    True,
                ),
                (
                    "v2/artwork/artwork_source_assoc/insert",
                    lambda r: [
                        {
                            "artwork_id": r["v2/artwork/artworks/insert"][0][0][
                                "artwork_id"
                            ],
                            **artwork.to_artwork_source_assoc_table(),
                        }
                    ],
                    True,
                ),
                (
                    "v2/artwork/artwork_artist_assoc/insert",
                    lambda r: [
                        {
                            "artwork_id": r["v2/artwork/artworks/insert"][0][0][
                                "artwork_id"
                            ],
                            **artwork.to_artwork_artist_assoc_table(),
                        }
                    ],
                    True,
                ),
                (
                    "v2/reference/references/insert",
                    lambda _: [artwork.to_references_table()],
                    True,
                ),
                (
                    "v2/reference/reference_artwork_assoc/insert",
                    lambda r: [
                        {
                            "artwork_id": r["v2/artwork/artworks/insert"][0][0][
                                "artwork_id"
                            ],
                            "reference_id": r["v2/reference/references/insert"][0][0][
                                "reference_id"
                            ],
                        }
                    ],
                    None,
                ),
            ]
        )
        return result["v2/artwork/artworks/insert"][0][0]["artwork_id"]
