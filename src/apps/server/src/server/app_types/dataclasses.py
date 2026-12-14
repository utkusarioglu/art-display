from dataclasses import dataclass


@dataclass
class ParsedUrl:
    path: str
    query: dict
