from art_library.artist import ArtistNew
from app_storage.db.types import ExecuteManyItem


def save_artist(n: ArtistNew) -> list[ExecuteManyItem]:
    return [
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
                    "artist_id": r["v2/artist/artists/insert"][0][0]["artist_id"],
                    "source_raw_data_id": r["v2/source/source_raw_data/insert"][0][0][
                        "source_raw_data_id"
                    ],
                }
            ],
            True,
        ),
        (
            "v2/artist/artist_source_assoc/insert",
            lambda r: [
                {
                    "artist_id": r["v2/artist/artists/insert"][0][0]["artist_id"],
                    **n.to_artist_source_assoc_table(),
                }
            ],
            True,
        ),
    ]
