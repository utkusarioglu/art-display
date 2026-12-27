import mimetypes
from typing import Union, TypedDict
from dataclasses import dataclass, field
import hashlib
from PIL import Image, ImageStat
from io import BytesIO
import json
from art_library.utils import string_normalize


class ImageTable(TypedDict):
    download_url: str
    source_url: Union[str, None]
    source_code: str
    artist: Union[str, None]
    title: Union[str, None]
    origin: Union[str, None]
    art_type: Union[str, None]
    description: Union[str, None]
    start_date: Union[int, None]
    completion_date: Union[int, None]
    width: int
    height: int
    current_location: Union[str, None]


class ArtworkClient(TypedDict):
    image_id: str
    source_url: Union[str, None]
    source_code: str
    artist: Union[str, None]
    title: Union[str, None]
    origin: Union[str, None]
    art_type: Union[str, None]
    description: Union[str, None]
    start_date: Union[int, None]
    completion_date: Union[int, None]
    width: int
    height: int
    current_location: Union[str, None]
    brightness: float
    genres: list[ArtworkGenre]
    tags: list[ArtworkTag]
    styles: list[ArtworkStyle]
    mediums: list[ArtworkMedium]
    venues: list[ArtworkVenue]


class ArtworkObject(TypedDict):
    content_type: str
    size: int
    extname: str
    hash: str
    brightness: float


class ArtworkRandomToClient(
    ArtworkClient,
    TypedDict,
):
    details_url: str
    image_id: str
    image_url: str


class ArtworkGenre(TypedDict):
    genre_id: str
    normalized_name: str


class ArtworkStyle(TypedDict):
    style_id: str
    normalized_name: str


class ArtworkMedium(TypedDict):
    medium_id: str
    normalized_name: str


class ArtworkVenue(TypedDict):
    venue_id: str
    normalized_name: str


class ArtworkTag(TypedDict):
    tag_id: str
    normalized_name: str


@dataclass
class ArtworkSaved:
    artwork_id: str
    source_url: Union[str, None]
    source_code: str
    artist: Union[str, None]
    title: Union[str, None]
    origin: Union[str, None]
    description: Union[str, None]
    start_date: Union[int, None]
    completion_date: Union[int, None]
    art_type: Union[str, None]
    current_location: Union[str, None]
    content_type: str
    image: bytes
    hash: str
    extname: str
    size: int
    object_key: str
    width: int
    height: int
    brightness: float
    genres: list[ArtworkGenre] = field(default_factory=list)
    styles: list[ArtworkStyle] = field(default_factory=list)
    tags: list[ArtworkTag] = field(default_factory=list)
    mediums: list[ArtworkMedium] = field(default_factory=list)
    venues: list[ArtworkVenue] = field(default_factory=list)

    def to_client(self) -> ArtworkClient:
        return {
            # "download_url": self.download_url,
            "image_id": self.artwork_id,
            "source_url": self.source_url,
            "artist": self.artist,
            "title": self.title,
            "description": self.description,
            "start_date": self.start_date,
            "completion_date": self.completion_date,
            "width": self.width,
            "height": self.height,
            "current_location": self.current_location,
            "origin": self.origin,
            "art_type": self.art_type,
            "source_code": self.source_code,
            "brightness": self.brightness,
            "genres": self.genres,
            "tags": self.tags,
            "styles": self.styles,
            "mediums": self.mediums,
            "venues": self.venues,
        }


@dataclass
class ArtworkNew:
    source_raw_data: bytes
    source_raw_data_content_type: str  # application/json text/plain etc
    artist_id: str
    source_external_id: str
    source_download_url: str
    source_page_url: Union[str, None]
    source_code: str
    # source_raw_data_id: str
    artist: Union[str, None]
    title: Union[str, None]
    creation_location: Union[str, None]
    description: Union[str, None]
    start_date: Union[int, None]
    completion_date: Union[int, None]
    art_type: Union[str, None]
    current_location: Union[str, None]
    content_type: str
    image: bytes
    genres: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    styles: list[str] = field(default_factory=list)
    mediums: list[str] = field(default_factory=list)
    venues: list[str] = field(default_factory=list)
    hash: str = field(init=False)
    extname: str = field(init=False)
    size: int = field(init=False)
    object_key: str = field(init=False)
    width: int = field(init=False)
    height: int = field(init=False)
    brightness: float = field(init=False)

    def __post_init__(self):
        self.size = len(self.image)
        self.hash = hashlib.sha256(self.image).hexdigest()
        extname = mimetypes.guess_extension(self.content_type)
        assert extname, "Extname shall be determined"
        self.extname = extname
        self.object_key = f"{self.hash}{self.extname}"
        with Image.open(BytesIO(self.image)) as image:
            width, height = image.size
            self.width = width
            self.height = height
            self.brightness = ImageStat.Stat(image.convert("L")).mean[0]

    def to_genres_table(self):
        return [{"normalized_name": string_normalize(n)} for n in self.genres]

    def to_tags_table(self):
        return [{"normalized_name": string_normalize(n)} for n in self.tags]

    def to_mediums_table(self):
        return [{"normalized_name": string_normalize(n)} for n in self.mediums]

    def to_venues_table(self):
        return [{"normalized_name": string_normalize(n)} for n in self.venues]

    def to_styles_table(self):
        return [{"normalized_name": string_normalize(n)} for n in self.styles]

    def to_source_raw_data_table(self):
        return {
            "source_code": self.source_code,
            "content_type": self.source_raw_data_content_type,
            "data_type": "artwork",
            "raw_data": json.dumps(self.source_raw_data).encode("utf-8"),
        }

    def to_artworks_table(self):
        return {
            "title": self.title,
            "description": self.description,
            "start_date": self.start_date,
            "completion_date": self.completion_date,
            "width": self.width,
            "height": self.height,
            "current_location": self.current_location,
            "creation_location": self.creation_location,
            "art_type": self.art_type,
        }

    def to_source_meta_table(self):
        return {
            "source_external_id": self.source_external_id,
            "source_download_url": self.source_download_url,
        }

    def to_references_table(self):
        refs = []
        if self.source_page_url is not None:
            refs.append(
                {
                    "reference_url": self.source_page_url,
                    "reference_type": "source_page",
                    "reference_description": "Artwork Source Page",
                }
            )
        refs.append(
            {
                "reference_url": self.source_download_url,
                "reference_type": "source_image",
                "reference_description": "Artwork Source Image",
            }
        )
        return refs

    def to_artwork_source_assoc_table(self):
        return {
            "source_code": self.source_code,
        }

    def to_objects_table(self) -> ArtworkObject:
        return {
            "content_type": self.content_type,
            "size": self.size,
            "extname": self.extname,
            "hash": self.hash,
            "brightness": self.brightness,
        }

    def to_artwork_artist_assoc_table(self):
        return {
            "artist_id": self.artist_id,
        }
