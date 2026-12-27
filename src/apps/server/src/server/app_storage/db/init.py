from app_storage.db.types import (
    ExecuteManyItem,
)

CREATE_LIST = [
    # Currently rootless
    "v2/events/create",
    "v2/object/objects/create",
    #
    # Artist root
    "v2/artist/artists/create",
    "v2/artist/artist_source_assoc/create",
    "v2/artist/artist_artist_assoc/create",
    "v2/artist/artist_source_raw_data_assoc/create",
    "v2/artist/artists/agg_v",
    #
    # Artwork root
    "v2/artwork/artworks/create",
    "v2/artwork/artwork_source_assoc/create",
    "v2/artwork/artwork_artist_assoc/create",
    "v2/artwork/artwork_object_assoc/create",
    "v2/artwork/artwork_source_raw_data_assoc/create",
    "v2/artwork/artwork_source_meta_assoc/create",
    "v2/artwork/artwork_genre_assoc/create",
    "v2/artwork/artwork_genre_assoc/agg_v",
    "v2/artwork/artwork_genre_assoc/json_group_of_artwork_id__agg_v",
    "v2/artwork/artwork_tag_assoc/create",
    "v2/artwork/artwork_tag_assoc/agg_v",
    "v2/artwork/artwork_tag_assoc/json_group_of_artwork_id__agg_v",
    "v2/artwork/artwork_style_assoc/create",
    "v2/artwork/artwork_style_assoc/agg_v",
    "v2/artwork/artwork_style_assoc/json_group_of_artwork_id__agg_v",
    "v2/artwork/artwork_medium_assoc/create",
    "v2/artwork/artwork_medium_assoc/agg_v",
    "v2/artwork/artwork_medium_assoc/json_group_of_artwork_id__agg_v",
    "v2/artwork/artwork_venue_assoc/create",
    "v2/artwork/artwork_venue_assoc/agg_v",
    "v2/artwork/artwork_venue_assoc/json_group_of_artwork_id__agg_v",
    "v2/artwork/artworks/agg_v",
    #
    # Source root
    "v2/source/source_raw_data/create",
    "v2/source/source_meta/create",
    "v2/source/sources/create",
    #
    # Reference root
    "v2/reference/references/create",
    "v2/reference/reference_artwork_assoc/create",
    "v2/reference/references/agg_v",
    #
    # Collection root
    "v2/collection/collections/create",
    "v2/collection/collection_artist_assoc/create",
    "v2/collection/collection_source_meta_assoc/create",
    "v2/collection/collection_source_assoc/create",
    "v2/collection/collections/DROP/agg_v",
    "v2/collection/collections/agg_v",
    #
    # Genre root
    "v2/genre/genres/create",
    #
    # tag root
    "v2/tag/tags/create",
    #
    # style root
    "v2/style/styles/create",
    #
    # media root
    "v2/medium/mediums/create",
    #
    # Venue (gallery) root
    "v2/venue/venues/create",
]

INIT_SQL: list[ExecuteManyItem] = [(n, None, None) for n in CREATE_LIST]
