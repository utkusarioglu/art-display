import requests
from abc import abstractmethod, ABC
from art_library.artwork import ArtworkNew


class IPlugin(ABC):
    @abstractmethod
    def get_new(self) -> ArtworkNew:
        pass


class PluginCommon(IPlugin):
    def _get_img(self, download_url: str):
        img = requests.get(download_url)
        content_type = img.headers.get("Content-Type")
        assert content_type, "Content type is required"
        return {
            "image": img.content,
            "content_type": content_type,
        }
