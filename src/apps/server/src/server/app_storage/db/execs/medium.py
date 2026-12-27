from art_library.artwork import ArtworkNew
from app_storage.db.types import ExecuteManyItem


def save_medium(artwork: ArtworkNew) -> list[ExecuteManyItem]:
    params = lambda _: artwork.to_mediums_table()
    return [
        ("v2/medium/mediums/insert", params, False),
        ("v2/medium/mediums/of_normalized_name", params, True),
        (
            "v2/artwork/artwork_medium_assoc/insert",
            lambda r: [
                {
                    "medium_id": g["medium_id"],
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
                }
                for g in r["v2/medium/mediums/of_normalized_name"][0]
            ],
            None,
        ),
    ]
