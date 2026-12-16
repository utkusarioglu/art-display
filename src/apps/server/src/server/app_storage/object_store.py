from pathlib import Path
from app_config.config import config
from app_storage.db import Db
import os
import hashlib


class ObjectStore:
    objects_path: Path

    def __init__(self) -> None:
        self.objects_path = config.get_objects_path()
        os.makedirs(self.objects_path, exist_ok=True)

    def save(self, key: str, bytes: bytes):
        with open(self.objects_path / key, "wb") as f:
            f.write(bytes)

    def read(self, key: str) -> bytes:
        with open(self.objects_path / key, "rb") as f:
            return f.read()

    def object_hash(self, obj: bytes) -> str:
        return hashlib.sha256(obj).hexdigest()
        # hasher = hashlib.sha256()

        # with open(path, "rb") as file:
        #     for chunk in iter(lambda: file.read(65536), b""):
        #         hasher.update(chunk)

        # return hasher.hexdigest()
