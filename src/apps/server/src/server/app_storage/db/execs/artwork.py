from art_library.artwork import ArtworkNew
from app_storage.db.types import ExecuteManyItem
from app_storage.db.execs.genre import save_genre
from app_storage.db.execs.tag import save_tag
from app_storage.db.execs.style import save_style
from app_storage.db.execs.medium import save_medium
from app_storage.db.execs.venue import save_venue


def save_artwork(artwork: ArtworkNew) -> list[ExecuteManyItem]:
    return [
        (
            "v2/artwork/artworks/insert",
            lambda _: [artwork.to_artworks_table()],
            True,
        ),
        *save_genre(artwork),
        *save_tag(artwork),
        *save_style(artwork),
        *save_medium(artwork),
        *save_venue(artwork),
        # source raw
        (
            "v2/source/source_raw_data/insert",
            lambda _: [artwork.to_source_raw_data_table()],
            True,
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
        # object
        (
            "v2/object/objects/insert",
            lambda _: [dict(artwork.to_objects_table())],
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
        # source meta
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
        # artist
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
        # reference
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
