from typing import TypedDict
import random
import requests
from abc import abstractmethod, ABC
from art_library.artwork import ArtworkNew, ArtworkSaved
from art_library.artist import ArtistNew
from art_library.collection import CollectionNew
from app_storage.storage import storage
from art_library.contants import UNKNOWN_ARTIST
import json


class SourceMetadata(TypedDict):
    source_code: str
    source_full_name: str
    source_home_url: str


class IPlugin(ABC):
    @property
    @abstractmethod
    def SOURCE_METADATA(self) -> SourceMetadata:
        pass

    @abstractmethod
    def get_new(self) -> ArtworkSaved:
        pass

    @abstractmethod
    def get_prev(self) -> ArtworkSaved:
        pass


class PluginCommon(IPlugin):
    UNKNOWN_ARTIST = UNKNOWN_ARTIST

    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super().__new__(cls)
        return cls.instance

    def _get_image(self, download_url: str):
        img = requests.get(download_url)
        content_type = img.headers.get("Content-Type")
        assert content_type, "Content type is required"
        return {
            "image": img.content,
            "content_type": content_type,
        }

    # def _save_new(self, n: ArtistNew, a: ArtistNew) -> ArtworkSaved:
    #     storage.save_artist(n)

    def _save_new_artist(self, n: ArtistNew) -> str:
        return storage.save_artist(n)

    def _save_source_raw_data(
        self,
        content_type: str,
        data_type: str,
        raw_data: bytes,
    ) -> str:
        source_raw_data_id = storage.save_source_raw_data(
            {
                "source_code": self.SOURCE_METADATA["source_code"],
                "content_type": content_type,
                "data_type": data_type,
                "raw_data": json.dumps(raw_data).encode("utf-8"),
            }
        )
        return source_raw_data_id

    def _save_new_artwork(
        self,
        a: ArtworkNew,
    ) -> ArtworkSaved:
        image_id = storage.save_artwork(a)
        return ArtworkSaved(
            source_url=a.source_page_url,
            artwork_id=image_id,
            object_key=a.object_key,
            source_code=a.source_code,
            artist=a.artist,
            title=a.title,
            origin=a.creation_location,
            description=a.description,
            start_date=a.start_date,
            completion_date=a.completion_date,
            art_type=a.art_type,
            current_location=a.current_location,
            content_type=a.content_type,
            image=a.image,
            hash=a.hash,
            extname=a.extname,
            size=a.size,
            width=a.width,
            height=a.height,
            brightness=a.brightness,
        )

    def _save_new_collection_list(self, a: list[CollectionNew]):
        storage.save_collection_list(a)

    def get_prev(self) -> ArtworkSaved:
        rows = storage.get_image_of_source(
            self.SOURCE_METADATA["source_code"],
        )
        row = random.choice(rows)
        image_bytes = storage.get_object_only(row["object_key"])
        return ArtworkSaved(
            artwork_id=row["artwork_id"],
            source_url=row["source_url"],
            source_code=row["source_code"],
            artist=row["artist"],
            title=row["title"],
            origin=row["origin"],
            description=row["description"],
            start_date=row["start_date"],
            completion_date=row["completion_date"],
            art_type=row["art_type"],
            current_location=row["current_location"],
            content_type=row["content_type"],
            image=image_bytes,
            hash=row["hash"],
            extname=row["extname"],
            size=row["size"],
            object_key=row["object_key"],
            width=row["width"],
            height=row["height"],
            brightness=row["brightness"],
        )
