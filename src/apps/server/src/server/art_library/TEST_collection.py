from app_storage.storage import storage
from art_library.collection import CollectionNew


def test():
    storage.save_collection_list(
        [
            CollectionNew(
                title="one",
                source_collection_id="1",
                artist_id="1",
                collection_type="series",
            ),
            CollectionNew(
                title="two",
                source_collection_id="2",
                artist_id="1",
                collection_type="series",
            ),
        ]
    )
