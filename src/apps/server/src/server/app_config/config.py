from pathlib import Path
import tomllib
import socket
import json


class AppConfig:
    def __init__(self) -> None:
        with open("config.toml", "rb") as f:
            self.config = tomllib.load(f)
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            self.ip = s.getsockname()[0]

    def get_report(self):
        return json.dumps(self.config)

    def get_db_path(self):
        storage = self.config["storage"]
        return Path(storage["db_path"])

    def get_objects_path(self):
        storage = self.config["storage"]
        return Path(storage["objects_path"])

    def get_server_host_port(self):
        server = self.config["server"]
        return (server["host"], int(server["port"]))

    def get_enable_sql_routes(self):
        server = self.config["server"]
        return server.get("enable_sql_routes", False)

    def get_enable_sys_routes(self):
        server = self.config["server"]
        return server.get("enable_sys_routes", False)

    def get_enable_app_routes(self):
        server = self.config["server"]
        return server.get("enable_app_routes", False)

    def get_server_port(self) -> int:
        server = self.config["server"]
        return int(server["port"])

    def get_allowed_origins(self) -> list[str]:
        server = self.config["server"]
        return [*server.get("allowed_origins", []), self.get_host_ip_port()]

    def get_host_ip(self) -> str:
        return self.ip

    def get_host_ip_port(self) -> str:
        return f"http://{self.get_host_ip()}:{self.get_server_port()}"

    def get_art_library_sources(self) -> list[str]:
        art = self.config["art_library"]
        return art["sources"]

    def get_art_library_source_weights(self) -> list[int]:
        art = self.config["art_library"]
        sources = art["sources"]
        weights = art.get(
            "source_weights",
            [1 for _ in range(len(art["sources"]))],
        )
        return weights

    def get_start_firefox(self) -> bool:
        display = self.config["display"]
        return display.get("start_firefox", True)

    def get_start_mouse_move(self) -> bool:
        display = self.config["display"]
        return display.get("start_mouse_move", True)


config = AppConfig()
