from typing import TypedDict, Union, Any
from dataclasses import dataclass, field
from .description import wikiart_to_markdown


class WikiArtDict(TypedDict):
    id: str
    title: str


@dataclass
class WikiArtArtist:
    raw_data: Any
    id: str  # wikiart id
    artistName: str
    url: str
    lastNameFirst: str
    birthDay: str  # "/Date(-1828051200000)/"
    deathDay: str
    birthDayAsString: str  # "January 28, 1912"
    deathDayAsString: str  # "January 28, 1912"
    image: str
    wikipediaUrl: str
    gender: str
    dictionaries: list[str]
    periods: list[WikiArtDict]
    series: list[WikiArtDict]  # This one may be incomplete
    activeYearsStart: int
    activeYearsCompletion: int
    biography: str
    gender: str
    originalArtistName: str
    relatedArtists: list[str]

    def __post_init__(self):
        self.biography = wikiart_to_markdown(self.biography or "")


@dataclass
class WikiArtArtwork:
    raw_data: Any
    id: str
    title: str
    url: str
    artistUrl: str
    artistName: str
    artistId: str
    image: str  # image download url
    width: int
    height: int
    description: Union[str, None] = None
    location: Union[str, None] = None  # where the work was made
    period: Union[WikiArtDict, None] = None
    serie: Union[WikiArtDict, None] = None
    sizeX: Union[float, None] = None
    sizeY: Union[float, None] = None
    diameter: Union[float, None] = None
    completitionYear: Union[int, None] = None  # Dudes have a typo in their api...
    genres: list[str] = field(default_factory=list)
    styles: list[str] = field(default_factory=list)
    media: list[str] = field(default_factory=list)
    galleries: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    dictionaries: list[str] = field(default_factory=list)

    def __post_init__(self):
        self.description = wikiart_to_markdown(self.description or "")
