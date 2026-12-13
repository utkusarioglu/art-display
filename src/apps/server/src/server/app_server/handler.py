from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
from app_types.dataclasses import HtmlResponse, ParsedUrl
from app_types.http import QueryParams, SupportedVerbs
from routes.registry import ROUTES


class Handler(BaseHTTPRequestHandler):
    def make_response(self, response: HtmlResponse):
        match response.payload:
            case bytes():
                payload = response.payload
                content_type = "text/html"
            case str():
                payload = json.dumps(response.payload).encode("utf-8")
                content_type = "application/json"
            case _:
                payload = json.dumps(response.payload).encode("utf-8")
                content_type = "application/json"

        print(content_type, payload)
        self.send_response(response.status)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(payload)

    def parse_url(self):
        url = urlparse(self.path)
        path = url.path
        query: QueryParams = parse_qs(url.query)
        return ParsedUrl(path, query)

    def do_route(self, verb: SupportedVerbs):
        url = self.parse_url()
        route = ROUTES.get(url.path)
        if not route:
            self.make_response(HtmlResponse("UNDEFINED ROUTE", 404))
            return
        handler = route.get(verb, None)
        if not handler:
            self.make_response(HtmlResponse("ROUTE DEF ERROR", 500))
            return
        response = handler(url.query)
        self.make_response(response)

    def do_GET(self):
        self.do_route("GET")

    def do_POST(self):
        self.do_route("POST")
