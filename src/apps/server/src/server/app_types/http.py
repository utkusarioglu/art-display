from collections.abc import Callable
from typing import Literal
from app_types.dataclasses import HtmlResponse

QueryParams = dict[str, list[str]]
RouteHandler = Callable[[QueryParams], HtmlResponse]
SupportedVerbs = Literal["GET", "POST"]
RouteSpec = dict[SupportedVerbs, RouteHandler]
RouteSpecDict = dict[str, RouteSpec]
