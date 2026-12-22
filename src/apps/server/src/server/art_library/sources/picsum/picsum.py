from art_library.artwork import ArtworkNew
from art_library.artist import ArtistNew
from art_library.plugin import PluginCommon, IPlugin
import random
import requests

BASE_URL = "https://picsum.photos/v2/list"


class Picsum(PluginCommon, IPlugin):
    @property
    def SOURCE_METADATA(self):
        return {
            "source_code": "picsum",
            "source_full_name": "Picsum Photos",
            "source_home_url": "https://picsum.photos",
        }

    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super().__new__(cls)
        return cls.instance

    def get_new(self):
        try:
            page = random.randrange(0, 11)
            response = requests.get(
                BASE_URL,
                params={
                    "page": page,
                    "limit": 100,
                },
            )
            data = response.json()
            index = random.randrange(0, len(data))
            artwork = data[index]

            download_url = artwork.get("download_url")
            assert download_url, "Source url is required"

            img = self._get_image(download_url)

            author = artwork.get("author")
            artwork = ArtworkNew(
                download_url=download_url,
                source_url=artwork.get("url"),
                artist=author,
                title=None,
                origin=None,
                description=None,
                start_date=None,
                completion_date=None,
                current_location=None,
                source_code="picsum",
                art_type=None,
                image=img["image"],
                content_type=img["content_type"],
            )
            if author is not None:
                self._save_new_artist(
                    ArtistNew(
                        full_name=author,
                        source_code="picsum",
                        artist_id_of_source=None,
                    )
                )
            return self._save_new_artwork(artwork)
        except Exception as e:
            print("fetch failed", e)
