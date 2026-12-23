from http.server import BaseHTTPRequestHandler
from collections.abc import Callable
from typing import Literal
from abc import ABC, abstractmethod


class RequestHandlerInterface(BaseHTTPRequestHandler, ABC):
    @abstractmethod
    def add_cors_headers(self) -> None:
        pass

    @abstractmethod
    def get_client(self) -> str:
        pass

    def get_body_text(self) -> str | None:
        pass


QueryParams = dict[str, list[str]]
RouteHandler = Callable[[RequestHandlerInterface, QueryParams], None]
SupportedVerbs = Literal["GET", "POST"]
RouteSpec = dict[SupportedVerbs, RouteHandler]
RouteSpecDict = dict[str, RouteSpec]
