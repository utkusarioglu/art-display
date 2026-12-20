from dataclasses import dataclass
from typing import TypedDict
from app_config.config import config
from app_types.artwork import ArtworkDetails
import random
from art_library.sources.picsum import Picsum
from art_library.sources.art_search import ArtSearch
from art_library.sources.wikiart.wikiart import WikiArt
from app_storage.storage import storage
from app_types.artwork import ArtworkRandomToClient

ART_SOURCES = config.get_art_library_sources()
ART_SOURCE_WEIGHTS = config.get_art_library_source_weights()


# def get_new_image():


def is_artwork_small(screen_size, artwork):
    return artwork.width < screen_size[0] and artwork.height < screen_size[1]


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


class ArtLibrary:
    def __get_new_image(self):
        source = random.choices(ART_SOURCES, ART_SOURCE_WEIGHTS)[0]
        match source:
            case "picsum":
                artwork = Picsum().get_one()
            case "art_search":
                artwork = ArtSearch().get_one()
            case "wikiart":
                artwork = WikiArt().get_one()
            case _:
                raise RuntimeError(f"No such source: {source}")
        assert artwork, "artwork required"
        return artwork

    def is_artwork_small(self, screen_size: ScreenSize, artwork: ArtworkDetails):
        return artwork.width < screen_size[0] and artwork.height < screen_size[1]

    def __fetch_new_work(self):
        artwork = self.__get_new_image()
        saved = storage.save_image(artwork)
        image_id = saved["image_id"]
        object_key = saved["object_key"]
        return (artwork, image_id, object_key)

    def get_random_work(self, filters: ArtworkSelectionFilters) -> LibraryArtwork:
        screen_size = filters["screen_size"]
        (
            artwork,
            image_id,
            object_key,
        ) = self.__fetch_new_work()
        if is_artwork_small(screen_size, artwork):
            raise ValueError(
                f"Image too small for current screen ({screen_size}) => {[artwork.width, artwork.height]}"
            )
        storage.log_entry("art/random", image_id)
        artwork = LibraryArtwork(
            artwork_client=artwork,
            image_id=image_id,
            details_url_pathname=f"/details/{image_id}",
            image_url_pathname=f"/object?key={object_key}",
        )
        return artwork
