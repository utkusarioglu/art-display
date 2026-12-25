from art_library.artwork import ArtworkNew, ArtworkSaved
from art_library.artist import ArtistNew
from art_library.plugin import PluginCommon, IPlugin
from app_storage.storage import storage
from typing import TypedDict
import requests
from art_library.sources.wikiart.wikiart_library import WikiArtLibrary
import json
from datetime import datetime, timezone, timedelta

ACCESS_KEY = "7723b7cb53744442"
SECRET_KEY = "9044c5a8e5bce55b"

BASE_URL = "https://www.wikiart.org/en/Api/2"
SOURCE_BASE_URL = "https://www.wikiart.org/en"

EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


class WikiArtSession(TypedDict):
    SessionKey: str
    MaxRequestsPerHour: int
    MaxSessionsPerHour: int


class WikiArt(PluginCommon, IPlugin):

    library: WikiArtLibrary
    is_connected = False

    @property
    def SOURCE_METADATA(self):
        return {
            "source_code": "wikiart",
            "source_full_name": "WikiArt - Visual Art Encyclopedia",
            "source_home_url": "https://www.wikiart.org",
        }

    def __init__(self):
        if hasattr(self, "init"):
            return
        self.init = True
        self.library = WikiArtLibrary(self.get_artist_works)

    def connect(self):
        print("connect")
        self.login()
        self.get_updated_artists()
        self.is_connected = True

    def login(self):
        response = requests.get(
            f"{BASE_URL}/login",
            params={
                "accessCode": ACCESS_KEY,
                "secretCode": SECRET_KEY,
            },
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
            # with open("artists.json", "w", encoding="utf-8") as f:
            #     f.write(json.dumps(data))
            # print("artists written")
            return data
        except Exception as e:
            print("_fetch_artists failed:", e)

    def _read_from_disk(self, filename: str):
        with open(filename, "r") as f:
            return json.loads(f.read())

    def get_updated_artists(self):
        try:
            # data = self._read_from_disk("artists.json")
            data = self._fetch_updated_artists()
            assert data, "Artist fetch needs to succeed"
            paginationToken: str = data["paginationToken"]
            artists: list[dict] = data["data"]
            hasMore: bool = data["hasMore"]
            for artist in artists:
                self.library.add_artist(artist)
        except Exception as e:
            print("get_updated", e)

    def _fetch_artist_works(self, artist_id: str) -> None | dict:
        try:
            # https://www.wikiart.org/en/api/2/PaintingsByArtist?id=57726d7aedc2cb3880b478b9&imageFormat=HD
            response = requests.get(
                f"{BASE_URL}/PaintingsByArtist",
                params={"id": artist_id, "imageFormat": "HD"},
            )
            data = response.json()
            # with open("works.json", "w") as f:
            #     f.write(response.text)
            # print("works written")
            return data
        except Exception as e:
            print("artist_works", e)

    def get_artist_works(self, artist_id: str):
        try:
            data = self._fetch_artist_works(artist_id)
            assert data
            # data = self._read_from_disk("works.json")
            for work in data["data"]:
                self.library.add_work(work)
        except Exception as e:
            print("artist_works", e)

    # def print(self):
    #     s = str(self.library)
    #     with open("all.json", "w") as f:
    #         f.write(s)
    #     print("must be written", s[0:100])

    def __convert_microsoft_json_date(self, date_str: str | None) -> datetime | None:
        if date_str is None:
            return None
        try:
            timestamp_ms = int(date_str[6:-2])
            print(timestamp_ms)
            date = EPOCH + timedelta(milliseconds=timestamp_ms)
            # date = datetime.fromtimestamp(timestamp_ms / 1000, tz=timezone.utc)
            return date
        except Exception as e:
            print("e", e)
            return None

    def get_new(self) -> ArtworkSaved:
        if not self.is_connected:
            self.connect()
        artist, artwork = self.library.get_random_artwork()

        source_url = f"{SOURCE_BASE_URL}/{artist.url}/{artwork.url}"

        img = self._get_image(artwork.image)
        author = artist.artistName
        artist_id = self._save_new_artist(
            ArtistNew(
                source_raw_data=artist.raw_data,
                source_raw_data_content_type="application/json",
                source_code="wikiart",
                source_artist_id=None,
                full_name=author,
                original_name=None,
                date_birth=self.__convert_microsoft_json_date(artist.birthDay),
                date_death=self.__convert_microsoft_json_date(artist.deathDay),
                date_active_years_start=None,  # TODO
                date_active_years_end=None,  # TODO
                biography=artist.biography,
                gender=artist.gender,
                entity_type="person",
                location_birth=None,
                location_death=None,
            )
        )

        return self._save_new_artwork(
            ArtworkNew(
                source_raw_data=artwork.raw_data,
                source_raw_data_content_type="application/json",
                artist_id=artist_id,
                source_artwork_id=artwork.id,
                source_download_url=artwork.image,
                source_page_url=source_url,
                artist=artist.artistName,
                title=artwork.title,
                creation_location=artwork.location,
                description=artwork.description,
                start_date=None,
                completion_date=artwork.completitionYear,
                current_location=None,
                source_code="wikiart",
                art_type=None,
                image=img["image"],
                content_type=img["content_type"],
            )
        )
