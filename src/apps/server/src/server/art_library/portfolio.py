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
    works: dict[str, WikiArtArtwork]
    collections: list[CollectionNew]

    def __init__(self, artist: dict) -> None:
        self.artist = WikiArtArtist(**artist, raw_data=artist)
        self.works = dict()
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
        listed = self.works.get(id)
        if listed:
            # title = work["title"]
            # print(f"Work {title} already listed")
            return
        self.works[id] = WikiArtArtwork(**work, raw_data=work)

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
