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

            author = artwork.get("author", self.UNKNOWN_ARTIST)
            artist_id = self._save_new_artist(
                ArtistNew(
                    source_raw_data=None,
                    source_raw_data_content_type="application/vnd.art-display.octet-stream.none",
                    source_code="picsum",
                    source_artist_id=None,
                    full_name=author,
                    original_name=None,
                    date_birth=None,
                    date_death=None,
                    date_active_years_start=None,
                    date_active_years_end=None,
                    biography=None,
                    gender=None,
                    entity_type=None,
                    location_birth=None,
                    location_death=None,
                )
            )
            return self._save_new_artwork(
                ArtworkNew(
                    source_raw_data=artwork,
                    source_raw_data_content_type="application/json",
                    artist_id=artist_id,
                    source_external_id=artwork["id"],
                    source_download_url=download_url,
                    source_page_url=artwork.get("url"),
                    artist=author,
                    title=None,
                    creation_location=None,
                    description=None,
                    start_date=None,
                    completion_date=None,
                    current_location=None,
                    source_code="picsum",
                    art_type=None,
                    image=img["image"],
                    content_type=img["content_type"],
                )
            )
        except Exception as e:
            self._get_logger().error(
                "Picsum fetch failed",
                extra={
                    "error": e,
                },
            )
