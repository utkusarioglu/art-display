import requests
import mimetypes
from typing import Any, Union, TypedDict
from abc import abstractmethod, ABC
from dataclasses import dataclass, field
import hashlib
from PIL import Image
from io import BytesIO


class ArtworkTable(TypedDict):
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


class ArtworkObject(TypedDict):
    content_type: str
    size: int
    extname: str
    hash: str


class ArtworkRandomToClient(
    ArtworkClient,
    TypedDict,
):
    details_url: str
    image_id: str
    image_url: str


class ArtworkSaved(TypedDict):
    image_id: str
    object_key: str


@dataclass
class ArtworkDetails:
    download_url: str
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
    hash: str = field(init=False)
    extname: str = field(init=False)
    size: int = field(init=False)
    object_key: str = field(init=False)
    width: int = field(init=False)
    height: int = field(init=False)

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

    def to_image_table(self) -> ArtworkTable:
        return {
            "download_url": self.download_url,
            "source_url": self.source_url,
            "source_code": self.source_code,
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
        }

    def to_client(self) -> ArtworkClient:
        return {
            "download_url": self.download_url,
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
        }

    def to_object_store(self) -> ArtworkObject:
        return {
            "content_type": self.content_type,
            "size": self.size,
            "extname": self.extname,
            "hash": self.hash,
        }


class IPlugin(ABC):
    @abstractmethod
    def get_one(self) -> ArtworkDetails:
        pass


class PluginCommon(IPlugin):
    def _get_img(self, download_url: str):
        img = requests.get(download_url)
        content_type = img.headers.get("Content-Type")
        assert content_type, "Content type is required"
        return {
            "content": img.content,
            "content_type": content_type,
        }
