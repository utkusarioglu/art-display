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


class ArtworkSelectionFilters(TypedDict):
    screen_size: ScreenSize


ScreenSize = tuple[int, int]
