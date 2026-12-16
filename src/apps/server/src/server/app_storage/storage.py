from app_config.config import config, AppConfig
import json
from typing import Union
from app_storage.db import Db
from app_storage.object_store import ObjectStore


class Storage:
    def __init__(self, config: AppConfig) -> None:
        self.images_path = config.get_objects_path()
        self.db = Db()
        self.store = ObjectStore()

    def insert_object(self, content_type: str, size: int):
        self.db.execute(
            "object/insert",
            [
                {
                    "content_type": content_type,
                    "size": size,
                },
            ],
        )

    def log_entry(self, event: str, details: Union[str, dict]):
        if isinstance(details, dict):
            details = json.dumps(details)
        self.db.execute(
            "log/insert",
            [
                {
                    "event": event,
                    "details": details,
                },
            ],
        )

    def get_all_object(self):
        return self.db.fetch_all_dict("object/all")

    def get_all_logs(self):
        return self.db.fetch_all_dict("log/all")


storage = Storage(config)
