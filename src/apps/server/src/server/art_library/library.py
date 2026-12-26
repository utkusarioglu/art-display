from app_config.config import config
from art_library.plugin import IPlugin
from art_library.artwork import ArtworkSaved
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
from art_library.TEST_collection import test

ART_SOURCES = config.get_art_library_sources()
ART_SOURCE_WEIGHTS = config.get_art_library_source_weights()

PLUGINS = [Picsum, ArtSearch, WikiArt]


class ArtLibrary:
    sources: dict[str, IPlugin] = {}

    def __init__(self) -> None:
        for c in PLUGINS:
            i = c()
            metadata = i.SOURCE_METADATA
            self.sources[metadata["source_code"]] = i
            storage.save_source(metadata)

    def __get_new_image(self) -> ArtworkSaved:
        source_desc = random.choices(ART_SOURCES, ART_SOURCE_WEIGHTS)[0].split(":")
        source_name = source_desc[0]
        source_type = (
            source_desc[1] if len(source_desc) > 1 else random.choice(["new", "prev"])
        )
        source = self.sources.get(source_name)
        if not source:
            raise RuntimeError(f"No such source: {source_name}")
        match source_type:
            case "new":
                artwork = source.get_new()
            case "prev":
                artwork = source.get_prev()
            case _:
                raise RuntimeError(f"Unknown source description: {source_desc}")
        assert artwork, "artwork required"
        return artwork

    def __is_artwork_small(
        self,
        screen_size: ScreenSize,
        artwork: ArtworkSaved,
    ):
        return artwork.width < screen_size[0] and artwork.height < screen_size[1]

    def get_random_work(self, filters: ArtworkSelectionFilters) -> LibraryArtwork:
        test()
        screen_size = filters["screen_size"]
        artwork = self.__get_new_image()
        if self.__is_artwork_small(screen_size, artwork):
            raise ValueError(
                f"Image too small for current screen ({screen_size}) => {[artwork.width, artwork.height]}"
            )
        storage.save_event("artwork/random", image_id=artwork.artwork_id)
        artwork = LibraryArtwork(
            artwork_client=artwork,
            details_url_pathname=f"/details/{artwork.artwork_id}",
            image_url_pathname=f"/object?key={artwork.object_key}",
        )
        return artwork

    def get_artwork_details(self, artwork_id: str) -> LibraryArtworkDetails:
        details = storage.get_artwork_details(artwork_id)
        assert details, "Image details must exist"
        return LibraryArtworkDetails(details, image_id=artwork_id)
