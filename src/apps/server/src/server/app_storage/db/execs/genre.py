from art_library.artwork import ArtworkNew
from app_storage.db.types import ExecuteManyItem


def save_genre(artwork: ArtworkNew) -> list[ExecuteManyItem]:
    params = lambda _: artwork.to_genres_table()
    return [
        ("v2/genre/genres/insert", params, False),
        ("v2/genre/genres/of_normalized_name", params, True),
    ]
