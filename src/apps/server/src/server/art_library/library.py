from typing import Callable, Union
from dataclasses import asdict
import json
import random
from art_library.types import WikiArtUpdatedArtist, WikiArtArtistWork


class ArtistAndWorks:
    artist: WikiArtUpdatedArtist
    works: dict[str, WikiArtArtistWork]

    def __init__(self, artist: dict) -> None:
        self.artist = WikiArtUpdatedArtist(**artist)
        self.works = dict()

    def add_work(self, work: dict):
        id = work["id"]
        listed = self.works.get(id)
        if listed:
            # title = work["title"]
            # print(f"Work {title} already listed")
            return
        self.works[id] = WikiArtArtistWork(**work)

    def has_works(self):
        return len(self.works.values()) > 0

    def get_random_work(self):
        return random.choice(list(self.works.values()))

    def __repr__(self) -> str:
        obj = {
            **asdict(self.artist),
            "works": [asdict(w) for w in self.works.values()],
        }
        return json.dumps(obj)


Fetch_Art_Cb = Callable[[str], Union[dict, None]]


class ArtLibrary:
    library: dict[str, ArtistAndWorks] = dict()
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
        )

    def add_artist(self, artist: dict):
        artist_id = artist["id"]
        listed = self.library.get(artist_id)
        if listed:
            return
        self.library[artist_id] = ArtistAndWorks(artist)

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
