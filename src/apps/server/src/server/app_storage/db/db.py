from art_library.artwork import ArtworkNew
from art_library.artist import ArtistNew
from art_library.collection import CollectionNew
from app_storage.db.sql.sql import Sql
from app_storage.db.init import INIT_SQL
from app_storage.db.execs.artwork import save_artwork
from app_storage.db.execs.artist import save_artist
from app_storage.decorators import first_elem_of_execute_one, not_none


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
                # !FIX this is inserting source external artist id like it belongs to the database. it should be retrieving the local artist id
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
        result = self.sql.execute_many(save_artist(n))
        return result["v2/artist/artists/insert"][0][0]["artist_id"]

    # def save_event(self, event_type: str, details: bytes):
    #     return self.sql.execute_one(
    #         "v2/events/insert",
    #         [{"event_type": event_type, "details": details}],
    #         None,
    #     )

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
        # genre_ids = self.save_genre_list(artwork.genres)
        result = self.sql.execute_many(save_artwork(artwork))
        return result["v2/artwork/artworks/insert"][0][0]["artwork_id"]

    @first_elem_of_execute_one
    def get_counts(self):
        return self.sql.execute_one("v2/_cross/count_stats", None, True)

    @not_none
    def get_artists_with_most_works(self, limit: int):
        return self.sql.execute_one(
            "v2/_cross/artist_with_most_works", [{"limit": limit}], True
        )

    def get_queries(self):
        return self.sql.get_queries()
