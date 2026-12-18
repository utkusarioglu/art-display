from dataclasses import dataclass, asdict
from typing import TypedDict
import json
import random


class WikiArtArtistPeriod(TypedDict):
    id: str
    title: str


class WikiArtArtistSeries(TypedDict):
    id: str
    title: str


@dataclass
class WikiArtUpdatedArtist:
    id: str
    artistName: str
    url: str
    lastNameFirst: str
    birthDay: str  # "/Date(-1828051200000)/",
    deathDay: str
    birthDayAsString: str  # "January 28, 1912"
    deathDayAsString: str  # "January 28, 1912"
    image: str
    wikipediaUrl: str
    dictionaries: list[str]
    periods: list[WikiArtArtistPeriod]
    series: list[WikiArtArtistSeries]  # This one may be incomplete
    activeYearsStart: int
    activeYearsCompletion: int
    biography: str
    gender: str
    originalArtistName: str
    relatedArtists: list[str]


@dataclass
class WikiArtArtistWork:
    id: str
    title: str
    url: str
    artistUrl: str
    artistName: str
    artistId: str
    completitionYear: int  # Dudes have a typo in their api...
    width: int
    image: str
    height: int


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

    def __repr__(self) -> str:
        obj = {
            **asdict(self.artist),
            "works": [asdict(w) for w in self.works.values()],
        }
        return json.dumps(obj)


class ArtLibrary:
    library: dict[str, ArtistAndWorks] = dict()

    def get_random_artist(self):
        # random_artist = random.choice(list(self.library.values()))
        random_artist = self.get_artist("57726d7aedc2cb3880b478b9")
        assert random_artist, "artist needs to exist"
        random_artwork = random.choice(list(random_artist.works.values()))
        return (
            random_artist.artist,
            random_artwork,
        )

    def add_artist(self, artist: dict):
        artist_id = artist["id"]
        listed = self.library.get(artist_id)
        if listed:
            # artist_name = artist["artistName"]
            # print(f"Artist {artist_name} already exists")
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
