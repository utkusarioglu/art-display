from art_library.artwork import ArtworkNew
from app_storage.db.types import ExecuteManyItem


def save_style(artwork: ArtworkNew) -> list[ExecuteManyItem]:
    params = lambda _: artwork.to_styles_table()
    return [
        ("v2/style/styles/insert", params, False),
        ("v2/style/styles/of_normalized_name", params, True),
        (
            "v2/artwork/artwork_style_assoc/insert",
            lambda r: [
                {
                    "style_id": g["style_id"],
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
                }
                for g in r["v2/style/styles/of_normalized_name"][0]
            ],
            None,
        ),
    ]
