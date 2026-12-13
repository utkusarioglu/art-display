from dataclasses import dataclass
from app_types.storage import JSONValue


@dataclass
class HtmlResponse:
    payload: JSONValue | bytes
    status: int


@dataclass
class ParsedUrl:
    path: str
    query: dict
