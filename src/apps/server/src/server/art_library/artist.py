from dataclasses import dataclass
import json
from typing import Any


@dataclass
class ArtistNew:
    source_raw_data: Any
    source_raw_data_content_type: str  # application/json text/plain etc
    full_name: str
    source_code: str
    source_artist_id: str | None

    def to_artists_table(self):
        return {
            "full_name": self.full_name,
        }

    def to_artist_source_assoc_table(self):
        return {
            "source_code": self.source_code,
            "source_artist_id": self.source_artist_id,
        }

    def to_source_raw_data_table(self):
        return {
            "source_code": self.source_code,
            "content_type": self.source_raw_data_content_type,
            "data_type": "artist",
            "raw_data": json.dumps(self.source_raw_data).encode("utf-8"),
        }
