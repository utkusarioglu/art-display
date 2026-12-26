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
    "v2/artist/artists/v_aggregate",
    #
    # Artwork root
    "v2/artwork/artworks/create",
    "v2/artwork/artwork_source_assoc/create",
    "v2/artwork/artwork_artist_assoc/create",
    "v2/artwork/artwork_object_assoc/create",
    "v2/artwork/artwork_source_raw_data_assoc/create",
    "v2/artwork/artwork_source_meta_assoc/create",
    "v2/artwork/artwork_genre_assoc/create",
    "v2/artwork/artworks/v_aggregate",
    "v2/artwork/artwork_genre_assoc/v_agg",
    #
    # Source root
    "v2/source/source_raw_data/create",
    "v2/source/source_meta/create",
    "v2/source/sources/create",
    #
    # Reference root
    "v2/reference/references/create",
    "v2/reference/reference_artwork_assoc/create",
    "v2/reference/references/v_aggregate",
    #
    # Collection root
    "v2/collection/collections/create",
    "v2/collection/collection_artist_assoc/create",
    "v2/collection/collection_source_meta_assoc/create",
    "v2/collection/collection_source_assoc/create",
    "v2/collection/collections/DROP_v_agg",
    "v2/collection/collections/v_agg",
    #
    # Genre root
    "v2/genre/genres/create",
]

INIT_SQL: list[ExecuteManyItem] = [(n, None, None) for n in CREATE_LIST]

# INIT_SQL: list[ExecuteManyItem] = [
#     # Currently rootless
#     ("v2/events/create", None, None),
#     ("v2/object/objects/create", None, None),
#     #
#     # Artist root
#     ("v2/artist/artists/create", None, None),
#     ("v2/artist/artist_source_assoc/create", None, None),
#     ("v2/artist/artist_artist_assoc/create", None, None),
#     ("v2/artist/artist_source_raw_data_assoc/create", None, None),
#     # ("v2/artist/artists/DROP_v_aggregate", None, None),
#     ("v2/artist/artists/v_aggregate", None, None),
#     #
#     # Artwork root
#     ("v2/artwork/artworks/create", None, None),
#     ("v2/artwork/artwork_source_assoc/create", None, None),
#     ("v2/artwork/artwork_artist_assoc/create", None, None),
#     ("v2/artwork/artwork_object_assoc/create", None, None),
#     ("v2/artwork/artwork_source_raw_data_assoc/create", None, None),
#     ("v2/artwork/artwork_source_meta_assoc/create", None, None),
#     ("v2/artwork/artworks/v_aggregate", None, None),
#     ("v2/artwork/artwork_genre_assoc/create", None, None),
#     #
#     # Source root
#     ("v2/source/source_raw_data/create", None, None),
#     ("v2/source/source_meta/create", None, None),
#     ("v2/source/sources/create", None, None),
#     #
#     # Reference root
#     ("v2/reference/references/create", None, None),
#     ("v2/reference/reference_artwork_assoc/create", None, None),
#     ("v2/reference/references/v_aggregate", None, None),
#     #
#     # Collection root
#     ("v2/collection/collections/create", None, None),
#     ("v2/collection/collection_artist_assoc/create", None, None),
#     ("v2/collection/collection_source_meta_assoc/create", None, None),
#     ("v2/collection/collection_source_assoc/create", None, None),
#     ("v2/collection/collections/DROP_v_agg", None, None),
#     ("v2/collection/collections/v_agg", None, None),
#     #
#     # Genre root
#     ("v2/genre/genres/create", None, None),
# ]
