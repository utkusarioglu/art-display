from dataclasses import dataclass


@dataclass
class ArtistNew:
    full_name: str
    source_code: str
    artist_id_of_source: str | None
