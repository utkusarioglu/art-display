from urllib.parse import urlparse, parse_qs
from app_config.config import config
from app_server.dataclasses import ParsedUrl
from app_server.types import (
    QueryParams,
    SupportedVerbs,
    RequestHandlerInterface,
)
from app_server.routes.registry import ROUTES
from app_logger import logger

IGNORED = ["/favicon.ico", "/.well-known", "/api/app/log", "/assets", "/app/log"]


class HttpHandler(RequestHandlerInterface):
    def get_client(self) -> str:
        return f"{self.client_address[0]}:{self.client_address[1]}"

    def add_cors_headers(self):
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")

        origin = self.headers.get("Origin")

        allowed_origins = config.get_allowed_origins()
        if origin in allowed_origins:
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")

    def log_request(self, code: int | str = "-", size: int | str = "-") -> None:
        for p in IGNORED:
            if self.path.startswith(p):
                return
        logger.info(
            "Request",
            extra={
                "code": code,
                "size": size,
                "path": self.path,
                "client": self.get_client(),
            },
        )

    def log_error(self, code: int | str = "-", size: int | str = "-") -> None:
        logger.error(
            "Request",
            extra={
                "code": code,
                "size": size,
                "path": self.path,
                "client": self.get_client(),
            },
        )

    def parse_url(self):
        url = urlparse(self.path)
        path = url.path
        query: QueryParams = parse_qs(url.query)
        return ParsedUrl(path, query)

    def do_route(self, verb: SupportedVerbs):
        url = self.parse_url()
        route = ROUTES.get(url.path, ROUTES.get("*"))
        if not route:

            logger.info("404", extra={"verb": verb})
            self.send_response(404)
            return
        handler = route.get(verb, None)
        if not handler:
            logger.info("500", extra={"verb": verb})
            self.send_response(500)
            return
        handler(self, url.query)

    def get_body_text(self) -> str | None:
        content_length = int(self.headers.get("Content-Length", 0))
        if not content_length:
            return None
        body = self.rfile.read(content_length)

        # If you expect text:
        body_text = body.decode("utf-8")
        return body_text

    def do_GET(self):
        self.do_route("GET")

    def do_POST(self):
        self.do_route("POST")

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header(
            "Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS"
        )
        self.send_header("Content-Disposition", "attachment")
        self.send_header("Access-Control-Max-Age", "86400")
        self.add_cors_headers()
        self.end_headers()

    # def log_message(self, format, *args):
    #     for p in IGNORED:
    #         if self.path.startswith(p):
    #             return

    #     super().log_message(format, *args)
