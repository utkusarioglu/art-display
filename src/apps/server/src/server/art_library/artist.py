from dataclasses import dataclass


@dataclass
class ArtistNew:
    full_name: str
    source_code: str
    source_artist_id: str | None
