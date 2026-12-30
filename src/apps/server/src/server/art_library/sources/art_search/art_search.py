from art_library.artwork import ArtworkNew
from art_library.artist import ArtistNew
from art_library.plugin import PluginCommon, IPlugin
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
    @property
    def SOURCE_METADATA(SELF):
        return {
            "source_code": "art_search",
            "source_full_name": "Art Search",
            "source_home_url": "https://artsearch.io",
        }

    def get_new(self):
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
            # example:
            # {'available': 3349, 'number': 1, 'offset': 82, 'artworks': [{'id': 25065832, 'title': 'Bord', 'image': 'https://img.artsearch.io/artworks/bord_anonymous583_1782.webp'}]}
            artworks = data["artworks"]
            artwork_index = random.randrange(0, len(artworks))
            artwork = artworks[artwork_index]

            download_url = artwork["image"]
            assert download_url, "Source url is required"

            img = self._get_image(download_url)

            author = artwork.get("author", self.UNKNOWN_ARTIST)
            artist_id = self._save_new_artist(
                ArtistNew(
                    source_raw_data=None,
                    source_raw_data_content_type="application/vnd.art-display.octet-stream.none",
                    source_code="art_search",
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
                    title=artwork.get("title"),
                    creation_location=artwork.get("origin"),
                    description=None,
                    start_date=artwork.get("start_date"),
                    completion_date=artwork.get("end_date"),
                    current_location=None,
                    art_type=art_type,
                    source_code="art_search",
                    image=img["image"],
                    content_type=img["content_type"],
                )
            )
        except Exception as e:
            self._get_logger().error(
                "Art search fetch failed",
                extra={
                    "error": e,
                },
            )
