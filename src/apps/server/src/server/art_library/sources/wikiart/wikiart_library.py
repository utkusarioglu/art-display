from typing import Callable, Union
from dataclasses import asdict
import requests
import random
from art_library.sources.wikiart.wikiart_types import (
    WikiArtArtwork,
)
from art_library.portfolio import ArtistPortfolio

Fetch_Art_Cb = Callable[[str], Union[dict, None]]

BASE_URL = "https://www.wikiart.org/en/Api/2"


class WikiArtLibrary:
    library: dict[str, ArtistPortfolio] = dict()
    fetch_art: Fetch_Art_Cb

    def __init__(self, fetch_art: Fetch_Art_Cb, logger) -> None:
        self.fetch_art = fetch_art
        self.logger = logger

    def get_random_artwork(self):
        random_artist = random.choice(list(self.library.values()))
        assert random_artist, "artist needs to exist"
        if not random_artist.has_works():
            self.fetch_art(random_artist.artist.id)
        random_artwork_id = random_artist.get_random_work()
        random_artwork = self._fetch_extended_artwork(random_artwork_id)
        return (
            random_artist.artist,
            random_artwork,
            random_artist.collections,
        )

    def _fetch_extended_artwork(self, artwork_id: str):
        # https://www.wikiart.org/en/api/2/Painting?id=57726e38edc2cb3880b62a41&imageFormat=HD
        response = requests.get(
            f"{BASE_URL}/Painting",
            params={"id": artwork_id, "imageFormat": "HD"},
        )
        assert response
        data = response.json()
        assert data
        return WikiArtArtwork(
            raw_data=data,
            id=data["id"],
            title=data["title"],
            url=data["url"],
            artistUrl=data["artistUrl"],
            artistName=data["artistName"],
            artistId=data["artistId"],
            image=data["image"],
            width=data["width"],
            height=data["height"],
            description=data["description"],
            location=data["location"],
            period=data["period"],
            serie=data["serie"],
            sizeX=data["sizeX"],
            sizeY=data["sizeY"],
            diameter=data["diameter"],
            completitionYear=data["completitionYear"],
            genres=data["genres"],
            styles=data["styles"],
            media=data["media"],
            galleries=data["galleries"],
            tags=data["tags"],
            dictionaries=data["dictionaries"],
        )

    def add_artist(self, artist: dict):
        artist_id = artist["id"]
        listed = self.library.get(artist_id)
        if listed:
            return
        self.library[artist_id] = ArtistPortfolio(artist)

    def get_artist(self, artist_id: str):
        return self.library.get(artist_id)

    def add_short_work(self, work: dict):
        artist_id = work["artistId"]
        artist = self.get_artist(artist_id)
        if not artist:
            title = work["title"]
            artist_name = work["artistName"]
            self.logger.warn(
                "Trying to push works to an artist that doesn't exit",
                extra={
                    "artist_name": artist_name,
                    "title": title,
                },
            )
            return
        artist.add_work(work)

    def __repr__(self) -> str:
        return str(list(self.library.values()))
