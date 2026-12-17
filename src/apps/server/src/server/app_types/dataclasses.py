from dataclasses import dataclass
from typing import Protocol


@dataclass
class ParsedUrl:
    path: str
    query: dict
