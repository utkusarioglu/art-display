from art_library.artwork import ArtworkNew
from app_storage.db.types import ExecuteManyItem


def save_venue(artwork: ArtworkNew) -> list[ExecuteManyItem]:
    params = lambda _: artwork.to_venues_table()
    return [
        ("v2/venue/venues/insert", params, False),
        ("v2/venue/venues/of_normalized_name", params, True),
        (
            "v2/artwork/artwork_venue_assoc/insert",
            lambda r: [
                {
                    "venue_id": g["venue_id"],
                    "artwork_id": r["v2/artwork/artworks/insert"][0][0]["artwork_id"],
                }
                for g in r["v2/venue/venues/of_normalized_name"][0]
            ],
            None,
        ),
    ]
