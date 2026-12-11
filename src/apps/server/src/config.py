from configparser import ConfigParser
from pathlib import Path


class ConfigReader:
    def __init__(self) -> None:
        self.config = ConfigParser()
        self.config.read("./config.toml")

    def get_server_host_port(self):
        server = self.config["server"]
        return (server["host"], int(server["port"]))

    def get_storage_path(self) -> Path:
        storage = self.config["storage"]
        return Path(storage["data_dir"])

    def get_sql_db_basename(self) -> str:
        storage = self.config["storage"]
        return storage["db"]


config = ConfigReader()
