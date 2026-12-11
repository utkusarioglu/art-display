from configparser import ConfigParser


class ConfigReader:
    def __init__(self) -> None:
        self.config = ConfigParser()
        self.config.read("./config.toml")

    def get_server_host_port(self):
        server = self.config["server"]
        return (server["host"], int(server["port"]))


config = ConfigReader()
