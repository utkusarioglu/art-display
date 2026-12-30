from pathlib import Path
from app_config.config import config
import os
import subprocess
import platform
from app_logger import logger


class ObjectStore:
    objects_root: Path

    def __init__(self) -> None:
        self.objects_root = config.get_objects_path()
        os.makedirs(self.objects_root, exist_ok=True)

    def __get_shard_path(self, key: str) -> Path:
        shard_path = self.objects_root / key[:2] / key[2:4]
        return shard_path

    def save(self, key: str, bytes: bytes):
        shard_path = self.__get_shard_path(key)
        os.makedirs(shard_path, exist_ok=True)
        with open(shard_path / key, "wb") as f:
            f.write(bytes)

    def read(self, key: str) -> bytes:
        shard_path = self.__get_shard_path(key)
        with open(shard_path / key, "rb") as f:
            return f.read()

    def get_total_size_bytes(self):
        try:
            if platform.system() == "Windows":
                command = [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    "(Get-ChildItem -LiteralPath $env:TARGET_PATH -Recurse -File | Measure-Object Length -Sum).Sum",
                ]
            else:
                command = ["du", "-sb", str(self.objects_root)]

            result = subprocess.check_output(
                command,
                text=True,
                env={**os.environ, "TARGET_PATH": str(self.objects_root)},
            )

            return int(result.split()[0])
        except Exception as e:
            logger.error(
                "error in get_total_size_bytes",
                extra={"error": e},
            )
            return 0
