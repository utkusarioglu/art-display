from pathlib import Path
import tomllib
import socket


class AppConfig:
    def __init__(self) -> None:
        with open("config.toml", "rb") as f:
            self.config = tomllib.load(f)
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            self.ip = s.getsockname()[0]

    def get_server_host_port(self):
        server = self.config["server"]
        return (server["host"], int(server["port"]))

    def get_server_port(self) -> int:
        server = self.config["server"]
        return int(server["port"])

    def get_storage_path(self) -> Path:
        storage = self.config["storage"]
        return Path(storage["data_dir"])

    def get_sql_db_basename(self) -> str:
        storage = self.config["storage"]
        return storage["db"]

    def get_detail_domain(self) -> str:
        art = self.config["art"]
        return art["detail_domain"]

    def get_allowed_origins(self) -> list[str]:
        server = self.config["server"]
        return [*server.get("allowed_origins", []), self.get_host_ip_port()]

    def get_host_ip(self) -> str:
        return self.ip

    def get_host_ip_port(self) -> str:
        return f"http://{self.get_host_ip()}:{self.get_server_port()}"


config = AppConfig()
