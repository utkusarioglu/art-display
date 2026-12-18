from app_types.artwork import PluginCommon, IPlugin, ArtworkDetails
import random
import requests

BASE_URL = "https://picsum.photos/v2/list"


class Picsum(PluginCommon, IPlugin):
    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super().__new__(cls)
        return cls.instance

    def get_one(self):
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

            img = self._get_img(download_url)

            return ArtworkDetails(
                download_url=download_url,
                source_url=artwork.get("url"),
                artist=artwork.get("author"),
                title=None,
                origin=None,
                description=None,
                start_date=None,
                completion_date=None,
                current_location=None,
                image=img["content"],
                content_type=img["content_type"],
                source_code="picsum",
                art_type=None,
            )
        except Exception as e:
            print("fetch failed", e)
