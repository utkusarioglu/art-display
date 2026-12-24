from dataclasses import dataclass
from art_library.artwork import ArtworkSaved, ArtworkRandomToClient

from typing import TypedDict


@dataclass
class LibraryArtwork:
    artwork_client: ArtworkSaved
    details_url_pathname: str
    image_url_pathname: str

    def to_client(self, host: str) -> ArtworkRandomToClient:
        return {
            **self.artwork_client.to_client(),
            "details_url": f"{host}{self.details_url_pathname}",
            "image_url": f"{host}{self.image_url_pathname}",
        }


@dataclass
class LibraryArtworkDetails:
    payload: dict
    image_id: str

    def to_client(self, host: str) -> dict:
        hash = self.payload["artwork__object__hash"]
        extname = self.payload["artwork__object__extname"]
        object_key = f"{hash}{extname}"
        object_hey = self.payload["artwork__object__object_key"]
        return {
            **self.payload,
            "artwork__url": f"{host}/object?key={object_key}",
        }


ScreenSize = tuple[int, int]


class ArtworkSelectionFilters(TypedDict):
    screen_size: ScreenSize
