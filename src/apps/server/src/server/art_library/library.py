from app_config.config import config
from art_library.artwork import ArtworkNew
import random
from art_library.sources.picsum.picsum import Picsum
from art_library.sources.art_search.art_search import ArtSearch
from art_library.sources.wikiart.wikiart import WikiArt
from app_storage.storage import storage
from art_library.types import (
    ScreenSize,
    LibraryArtwork,
    ArtworkSelectionFilters,
    LibraryArtworkDetails,
)

ART_SOURCES = config.get_art_library_sources()
ART_SOURCE_WEIGHTS = config.get_art_library_source_weights()


class ArtLibrary:
    def __get_new_image(self):
        source = random.choices(ART_SOURCES, ART_SOURCE_WEIGHTS)[0]
        match source:
            case "picsum":
                artwork = Picsum().get_new()
            case "art_search":
                artwork = ArtSearch().get_new()
            case "wikiart":
                artwork = WikiArt().get_new()
            case _:
                raise RuntimeError(f"No such source: {source}")
        assert artwork, "artwork required"
        return artwork

    def __is_artwork_small(
        self,
        screen_size: ScreenSize,
        artwork: ArtworkNew,
    ):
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
        if self.__is_artwork_small(screen_size, artwork):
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

    def get_artwork_details(self, image_id: str) -> LibraryArtworkDetails:
        rows = storage.get_image_details(image_id)
        assert rows, "Image details must exist"
        assert len(rows) == 1, "Only one image detail should return"
        return LibraryArtworkDetails(rows[0], image_id=image_id)
