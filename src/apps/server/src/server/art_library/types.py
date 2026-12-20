from dataclasses import dataclass
from app_types.artwork import ArtworkDetails, ArtworkRandomToClient
from typing import TypedDict


@dataclass
class LibraryArtwork:
    artwork_client: ArtworkDetails
    image_id: str
    details_url_pathname: str
    image_url_pathname: str

    def to_client(self, host: str) -> ArtworkRandomToClient:
        return {
            **self.artwork_client.to_client(),
            "image_id": self.image_id,
            "details_url": f"{host}{self.details_url_pathname}",
            "image_url": f"{host}{self.image_url_pathname}",
        }


@dataclass
class LibraryArtworkDetails:
    payload: dict
    image_id: str

    def to_client(self, host: str) -> dict:
        hash = self.payload["hash"]
        extname = self.payload["extname"]
        object_key = f"{hash}{extname}"
        return {
            **self.payload,
            "image_id": self.image_id,
            "image_url": f"{host}/object?key={object_key}",
        }


class ArtworkSelectionFilters(TypedDict):
    screen_size: ScreenSize


ScreenSize = tuple[int, int]
