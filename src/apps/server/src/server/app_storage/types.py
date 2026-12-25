from typing import TypeAlias, Literal

JSONValue: TypeAlias = (
    dict[str, "JSONValue"] | list["JSONValue"] | str | int | float | bool | None
)

EventTypes = Literal[
    "artwork/new",
    "artwork/random",
    "view/artwork",
    "view/details",
    "runtime/startup",
    "runtime/shutdown",
    "server/response",
    "interact",
]
