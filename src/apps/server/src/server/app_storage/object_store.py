from pathlib import Path
from app_config.config import config
from app_storage.db import Db
import os


class ObjectStore:
    objects_path: Path

    def __init__(self) -> None:
        self.objects_path = config.get_objects_path()
        os.makedirs(self.objects_path, exist_ok=True)
