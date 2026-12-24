from dataclasses import dataclass


@dataclass
class ArtistNew:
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
