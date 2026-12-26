from dataclasses import asdict
import json
import random
from art_library.sources.wikiart.wikiart_types import (
    WikiArtArtist,
    WikiArtArtwork,
)
from art_library.collection import CollectionNew


class ArtistPortfolio:
    artist: WikiArtArtist
    works: set[str]
    collections: list[CollectionNew]

    def __init__(self, artist: dict) -> None:
        self.artist = WikiArtArtist(**artist, raw_data=artist)
        self.works = set()
        self.collections = []
        for p in artist["periods"]:
            self.add_collection(p, "period")
        for p in artist["series"]:
            self.add_collection(p, "series")

    def add_collection(self, n: dict, collection_type: str):
        self.collections.append(
            CollectionNew(
                n["title"],
                n["id"],
                self.artist.id,
                collection_type,
            )
        )

    def add_work(self, work: dict):
        id = work["id"]
        if id in self.works:
            return
        self.works.add(id)

    def has_works(self):
        return len(self.works) > 0

    def get_random_work(self):
        return random.choice(list(self.works))
