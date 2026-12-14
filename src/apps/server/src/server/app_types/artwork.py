# export interface ArtworkDetailsSchema {
#   url: string;
#   artist: string;
#   title: string;
#   origin: string;
#   description: string;
#   infoUrl: string;
#   dates: {
#     start: number;
#     end: number;
#   };
#   request: {
#     params: Record<string, any> | undefined;
#     url: URL;
#     response: Response;
#   };
# }

from typing import TypedDict


class ArtworkDetailsSchema(TypedDict):
    url: str
    artist: str
    title: str
    origin: str
    description: str
    detailsUrl: str
    id: str


#   dates: {
#     "": int
#     end: int
#   };
#   request: {
#     params: Record<string, any> | undefined;
#     url: URL;
#     response: Response;
#   };
