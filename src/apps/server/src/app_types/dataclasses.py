from dataclasses import dataclass


@dataclass
class HtmlResponse:
    payload: dict | str
    status: int


@dataclass
class ParsedUrl:
    path: str
    query: dict
