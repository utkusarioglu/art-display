from typing import Callable, Union
from dataclasses import asdict
import random
from art_library.sources.wikiart.wikiart_types import (
    WikiArtArtist,
    WikiArtArtwork,
)
from art_library.portfolio import ArtistPortfolio

Fetch_Art_Cb = Callable[[str], Union[dict, None]]


class WikiArtLibrary:
    library: dict[str, ArtistPortfolio] = dict()
    fetch_art: Fetch_Art_Cb

    def __init__(self, fetch_art: Fetch_Art_Cb) -> None:
        self.fetch_art = fetch_art

    def get_random_artwork(self):
        random_artist = random.choice(list(self.library.values()))
        assert random_artist, "artist needs to exist"
        if not random_artist.has_works():
            self.fetch_art(random_artist.artist.id)
        random_artwork = random_artist.get_random_work()
        return (
            random_artist.artist,
            random_artwork,
            random_artist.collections,
        )

    def add_artist(self, artist: dict):
        artist_id = artist["id"]
        listed = self.library.get(artist_id)
        if listed:
            return
        self.library[artist_id] = ArtistPortfolio(artist)

    def get_artist(self, artist_id: str):
        return self.library.get(artist_id)

    def add_work(self, work: dict):
        artist_id = work["artistId"]
        artist = self.get_artist(artist_id)
        if not artist:
            title = work["title"]
            artist_name = work["artistName"]
            print(
                f"Artist '{artist_name}' doesn't exist. work '{title}' cannot be added"
            )
            return
        artist.add_work(work)

    def __repr__(self) -> str:
        return str(list(self.library.values()))
