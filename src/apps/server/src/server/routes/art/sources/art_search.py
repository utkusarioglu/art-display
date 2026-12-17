from app_types.artwork import PluginCommon, IPlugin, ArtworkDetails
import random
import requests

ART_SEARCH_API_KEY = "d9168e0e57694e459c92207c7a63fb78"

ART_TYPES = [
    "photograph",
    "painting",
    "digital_art",
    "sculpture",
    "drawing",
    "miniature",
]

BASE_URL = "https://api.artsearch.io/artworks"


class ArtSearch(PluginCommon, IPlugin):
    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super().__new__(cls)
        return cls.instance

    def get_one(self):
        try:
            art_type = ART_TYPES[random.randrange(0, len(ART_TYPES))]
            params = {
                "type": art_type,
                "offset": random.randrange(0, 1000),
                "number": 1,
            }
            response = requests.get(
                BASE_URL,
                params=params,
                headers={
                    "x-api-key": ART_SEARCH_API_KEY,
                },
            )
            data = response.json()
            artworks = data["artworks"]
            artwork_index = random.randrange(0, len(artworks))
            artwork = artworks[artwork_index]

            download_url = artwork["image"]
            assert download_url, "Source url is required"

            img = requests.get(download_url)
            content_type = img.headers.get("Content-Type")
            assert content_type, "Content type is required"

            return ArtworkDetails(
                download_url=download_url,
                source_url=artwork.get("url"),
                artist=artwork.get("author"),
                title=artwork.get("title"),
                origin=artwork.get("origin"),
                description=None,
                start_date=artwork.get("start_date"),
                completion_date=artwork.get("end_date"),
                current_location=None,
                image=img.content,
                content_type=content_type,
                art_type=art_type,
                source_code="art_search",
            )
        except Exception as e:
            print("fetch failed", e)
