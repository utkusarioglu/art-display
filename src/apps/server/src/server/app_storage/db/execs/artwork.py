from art_library.artwork import ArtworkNew
from app_storage.db.types import ExecuteManyItem
from app_storage.db.execs.genre import save_genre


def save_artwork(artwork: ArtworkNew) -> list[ExecuteManyItem]:
    return [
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
        *save_genre(artwork),
        (
            "v2/artwork/artwork_genre_assoc/insert",
            lambda r: [
                {
                    "genre_id": g["genre_id"],
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
                }
                for g in r["v2/genre/genres/of_normalized_name"][0]
            ],
            None,
        ),
        (
            "v2/artwork/artwork_source_raw_data_assoc/insert",
            lambda r: [
                {
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
                    "source_raw_data_id": r["v2/source/source_raw_data/insert"][0][0][
                        "source_raw_data_id"
                    ],
                }
            ],
            True,
        ),
        (
            "v2/artwork/artwork_object_assoc/insert",
            lambda r: [
                {
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
                    "object_id": r["v2/object/objects/insert"][0][0]["object_id"],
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
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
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
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
                    **artwork.to_artwork_source_assoc_table(),
                }
            ],
            True,
        ),
        (
            "v2/artwork/artwork_artist_assoc/insert",
            lambda r: [
                {
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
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
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
                    "reference_id": r["v2/reference/references/insert"][0][0][
                        "reference_id"
                    ],
                }
            ],
            None,
        ),
    ]
