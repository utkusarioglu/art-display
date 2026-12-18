from app_types.artwork import PluginCommon, IPlugin, ArtworkDetails
from typing import TypedDict
import requests
from lib import ArtLibrary
import json

ACCESS_KEY = "7723b7cb53744442"
SECRET_KEY = "9044c5a8e5bce55b"

BASE_URL = "https://www.wikiart.org/en/Api/2"


class WikiArtSession(TypedDict):
    SessionKey: str
    MaxRequestsPerHour: int
    MaxSessionsPerHour: int
    # {"SessionKey": "48d75b0ecf81", "MaxRequestsPerHour": 400, "MaxSessionsPerHour": 10}


class WikiArt(PluginCommon, IPlugin):
    library = ArtLibrary()

    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super().__new__(cls)
        return cls.instance

    def __init__(self):
        self.get_updated_artists()
        self.get_artist_works("57726d7aedc2cb3880b478b9")

    def login(self):
        response = requests.get(
            f"{BASE_URL}/login",
            params={"accessCode": ACCESS_KEY, "secretCode": SECRET_KEY},
        )
        if response.status_code != 200:
            raise RuntimeError("Cannot login to wikiart")
        session = response.json()
        self.session = session

    def _fetch_updated_artists(self):
        try:
            # https://www.wikiart.org/en/api/2/UpdatedArtists?fromDate=0
            response = requests.get(
                f"{BASE_URL}/UpdatedArtists", params={"fromDate": 0}
            )
            data = response.json()
            with open("artists.json", "w", encoding="utf-8") as f:
                f.write(json.dumps(data))
            print("artists written")
            return data
        except Exception as e:
            print("_fetch_artists failed:", e)

    def _read_from_disk(self, filename: str):
        with open(filename, "r") as f:
            return json.loads(f.read())

    def get_updated_artists(self):
        try:
            data = self._read_from_disk("artists.json")
            # data = self._fetch_updated_artists()
            paginationToken: str = data["paginationToken"]
            artists: list[dict] = data["data"]
            hasMore: bool = data["hasMore"]
            for artist in artists:
                self.library.add_artist(artist)
        except Exception as e:
            print("get_updated", e)

    def _fetch_artist_works(self, artist_id: str):
        try:
            # https://www.wikiart.org/en/api/2/PaintingsByArtist?id=57726d7aedc2cb3880b478b9&imageFormat=HD
            response = requests.get(
                f"{BASE_URL}/PaintingsByArtist",
                params={"id": artist_id, "imageFormat": "HD"},
            )
            data = response.json()
            with open("works.json", "w") as f:
                f.write(response.text)
            print("works written")
            return data
        except Exception as e:
            print("artist_works", e)

    def get_artist_works(self, artist_id: str):
        try:
            # data = self._fetch_artist_works(artist_id)
            data = self._read_from_disk("works.json")
            for work in data["data"]:
                self.library.add_work(work)
        except Exception as e:
            print("artist_works", e)

    def print(self):
        s = str(self.library)
        with open("all.json", "w") as f:
            f.write(s)
        print("must be written", s[0:100])

    def get_one(self) -> ArtworkDetails:
        artist, artwork = self.library.get_random_artist()
        source_url = f"source:{artwork.url}"
        img = self._get_img(artwork.image)
        return ArtworkDetails(
            download_url=artwork.image,
            source_url=source_url,
            artist=artist.artistName,
            title=artwork.title,
            origin=None,
            description=None,
            start_date=None,
            completion_date=artwork.completitionYear,
            current_location=None,
            image=img["content"],
            content_type=img["content_type"],
            source_code="wikiart",
            art_type=None,
        )
