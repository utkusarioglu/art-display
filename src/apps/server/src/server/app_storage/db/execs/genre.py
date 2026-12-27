from art_library.artwork import ArtworkNew
from app_storage.db.types import ExecuteManyItem


def save_genre(artwork: ArtworkNew) -> list[ExecuteManyItem]:
    params = lambda _: artwork.to_genres_table()
    return [
        ("v2/genre/genres/insert", params, False),
        ("v2/genre/genres/of_normalized_name", params, True),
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
    ]
