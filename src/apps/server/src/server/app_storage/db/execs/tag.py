from art_library.artwork import ArtworkNew
from app_storage.db.types import ExecuteManyItem


def save_tag(artwork: ArtworkNew) -> list[ExecuteManyItem]:
    params = lambda _: artwork.to_tags_table()
    return [
        ("v2/tag/tags/insert", params, False),
        ("v2/tag/tags/of_normalized_name", params, True),
        (
            "v2/artwork/artwork_tag_assoc/insert",
            lambda r: [
                {
                    "tag_id": g["tag_id"],
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
                }
                for g in r["v2/tag/tags/of_normalized_name"][0]
            ],
            None,
        ),
    ]
