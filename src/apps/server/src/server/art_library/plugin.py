from typing import TypedDict
import random
import requests
from abc import abstractmethod, ABC
from art_library.artwork import ArtworkNew, ArtworkSaved
from art_library.artist import ArtistNew
from app_storage.storage import storage
from art_library.contants import UNKNOWN_ARTIST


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

    def _get_image(self, download_url: str):
        img = requests.get(download_url)
        content_type = img.headers.get("Content-Type")
        assert content_type, "Content type is required"
        return {
            "image": img.content,
            "content_type": content_type,
        }

    def _save_new_artist(self, n: ArtistNew) -> str:
        return storage.save_artist(n)

    def _save_new_artwork(self, n: ArtworkNew) -> ArtworkSaved:
        image_id = storage.save_image(n)
        return ArtworkSaved(
            source_url=n.source_page_url,
            artwork_id=image_id,
            object_key=n.object_key,
            source_code=n.source_code,
            artist=n.artist,
            title=n.title,
            origin=n.creation_location,
            description=n.description,
            start_date=n.start_date,
            completion_date=n.completion_date,
            art_type=n.art_type,
            current_location=n.current_location,
            content_type=n.content_type,
            image=n.image,
            hash=n.hash,
            extname=n.extname,
            size=n.size,
            width=n.width,
            height=n.height,
            brightness=n.brightness,
        )

    def get_prev(self) -> ArtworkSaved:
        rows = storage.get_image_of_source(
            self.SOURCE_METADATA["source_code"],
        )
        assert rows
        assert len(rows) > 0
        rows = random.choice(rows)
        image = storage.get_object(rows["object_key"])
        return ArtworkSaved(
            artwork_id=rows["artwork_id"],
            source_url=rows["source_url"],
            source_code=rows["source_code"],
            artist=rows["artist"],
            title=rows["title"],
            origin=rows["origin"],
            description=rows["description"],
            start_date=rows["start_date"],
            completion_date=rows["completion_date"],
            art_type=rows["art_type"],
            current_location=rows["current_location"],
            content_type=rows["content_type"],
            image=image,
            hash=rows["hash"],
            extname=rows["extname"],
            size=rows["size"],
            object_key=rows["object_key"],
            width=rows["width"],
            height=rows["height"],
            brightness=rows["brightness"],
        )
