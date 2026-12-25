from dataclasses import dataclass
import json
from typing import Any, Literal
from datetime import datetime

type ArtistEntityType = Literal["person", "group"]


@dataclass
class ArtistNew:
    source_raw_data: Any
    source_raw_data_content_type: str  # application/json text/plain etc

    source_code: str
    source_artist_id: str | None

    full_name: str
    original_name: str | None
    date_birth: datetime | None
    date_death: datetime | None
    date_active_years_start: datetime | None
    date_active_years_end: datetime | None
    biography: str | None
    gender: str | None
    entity_type: ArtistEntityType | None
    location_birth: str | None
    location_death: str | None

    def to_artists_table(self):
        return {
            "full_name": self.full_name,
            "original_name": self.original_name,
            "date_birth": self.date_birth,
            "date_death": self.date_death,
            "date_active_years_start": self.date_active_years_start,
            "date_active_years_end": self.date_active_years_end,
            "biography": self.biography,
            "gender": self.gender,
            "entity_type": self.entity_type,
            "location_birth": self.location_birth,
            "location_death": self.location_death,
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
