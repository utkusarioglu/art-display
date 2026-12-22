from pathlib import Path
from app_config.config import config
import os


class ObjectStore:
    objects_root: Path

    def __init__(self) -> None:
        self.objects_root = config.get_objects_path()
        os.makedirs(self.objects_root, exist_ok=True)

    def __get_shard_path(self, key: str) -> Path:
        shard_path = self.objects_root / key[:2] / key[2:4]
        return shard_path

    def save(self, key: str, bytes: bytes):
        shard_path = self.__get_shard_path(key)
        os.makedirs(shard_path, exist_ok=True)
        with open(shard_path / key, "wb") as f:
            f.write(bytes)

    def read(self, key: str) -> bytes:
        shard_path = self.__get_shard_path(key)
        with open(shard_path / key, "rb") as f:
            return f.read()
