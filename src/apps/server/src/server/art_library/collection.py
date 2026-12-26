from dataclasses import dataclass
from art_library.utils import string_normalize


@dataclass
class CollectionNew:
    title: str
    source_collection_id: str
    source_external_artist_id: str
    collection_type: str

    def to_collections_table(self):
        return {
            "collection_type": self.collection_type,
            "normalized_title": string_normalize(self.title),
        }

    def to_collection_meta_table(self):
        return {
            "source_collection_id": self.source_collection_id,
        }

    def to_collection_artist_assoc_table(self):
        return {"artist_id": self.source_external_artist_id}
