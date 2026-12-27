from art_library.artwork import ArtworkNew
from art_library.artist import ArtistNew
from art_library.collection import CollectionNew
from app_config.config import config, AppConfig
from app_storage.object.object import ObjectStore
from app_storage.db.db import Db
from app_storage.types import EventTypes
from app_storage.decorators import only_one, at_least_one, not_none
import json

# import bbcode


# def TEMP_description_parser(text: str):
#     parser = bbcode.Parser()

#     parser.add_simple_formatter("i", "*%(value)s*")

#     def render_url(tag_name, value, options, parent, context):
#         href = options.get("href", "")
#         return f"[{value}]({href})"

#     parser.add_formatter("url", render_url)

#     markdown = parser.format(text)
#     return markdown


class Storage:
    def __init__(self, config: AppConfig) -> None:
        self.images_path = config.get_objects_path()
        self.db = Db()
        self.store = ObjectStore()

    def save_source(self, metadata: dict) -> None:
        self.db.save_source(metadata)

    def save_artist(self, n: ArtistNew):
        return self.db.save_artist(n)

    def save_collection_list(self, n: list[CollectionNew]):
        self.db.save_collection_list(n)

    def save_genre_list(self, n: list[str]):
        results = self.db.save_genre_list(n)
        return list(set(results))

    def save_artwork(self, artwork: ArtworkNew) -> str:
        image_id = self.db.save_artwork(artwork)
        self.store.save(artwork.object_key, artwork.image)
        return image_id

    def get_object_only(self, key: str) -> bytes:
        image_bytes = self.store.read(key)
        return image_bytes

    def get_object(self, key: str) -> dict:
        object = self.db.get_object_of_key(key)
        image_bytes = self.get_object_only(key)
        return {
            "image": image_bytes,
            "content_type": object["content_type"],
            "size": object["size"],
        }

    def save_source_raw_data(self, raw_data: dict) -> str:
        return self.db.save_source_raw_data(raw_data)

    @not_none
    def get_all(self, type: str):
        match type:
            case "objects":
                return self.db.get_all_object()
            case "events":
                return self.db.get_all_events()
            case "image/details":
                return self.db.get_all_artwork_details()
            case "views":
                return self.db.get_all_of_event_type("view")
            case _:
                raise RuntimeError(f"Unrecognized get_all type: {type}")

    def save_event(self, event_type: EventTypes, **details):
        self.db.save_event(event_type, json.dumps(details).encode("utf-8"))

    def get_artwork_details(self, artwork_id: str):
        artwork = self.db.get_artwork_n_artist(artwork_id)
        assert artwork
        artwork = artwork[0]
        assert artwork
        references = self.db.get_artwork_references(artwork_id)
        assert references, f"no references: {references}"
        artwork["references"] = references
        # artwork["artwork__description"] = TEMP_description_parser(
        #     artwork["artwork__description"]
        # )
        return artwork

    @at_least_one
    def get_image_of_source(self, source_code: str):
        return self.db.get_artwork_of_source(source_code)


storage = Storage(config)
