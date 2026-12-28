from pathlib import Path
from app_config.config import config
import os
import subprocess
import platform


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
        # if platform.system() == "Windows":
        #     command = [
        #         "powershell",
        #         "-NoProfile",
        #         "-Command",
        #         f"(Get-ChildItem -LiteralPath '{self.objects_root}' -Recurse -File | Measure-Object -Property Length -Sum).Sum",
        #     ]
        # else:
        #     command = ["du", "-sb", self.objects_root]

        # result = subprocess.check_output(command, text=True).strip()

        # return int(result.split()[0] if platform.system() != "Windows" else result or 0)
        # size = int(
        #     subprocess.check_output(
        #         ["du", "-sb", self.objects_root],
        #         text=True,
        #     ).split()[0]
        # )
        # return size

        # path = self.objects_root
        # if platform.system() == "Windows":
        #     command = [
        #         "powershell",
        #         "-NoProfile",
        #         "-Command",
        #         "$p = $args[0]; (Get-ChildItem -LiteralPath $p -Recurse -File | Measure-Object Length -Sum).Sum",
        #         path,
        #     ]
        #     return int(subprocess.check_output(command, text=True).strip() or 0)

        # result = subprocess.check_output(
        #     ["du", "-sb", path],
        #     text=True,
        # )
        # return int(result.split()[0])

        if platform.system() == "Windows":
            command = [
                "powershell",
                "-NoProfile",
                "-Command",
                "(Get-ChildItem -LiteralPath $env:TARGET_PATH -Recurse -File | Measure-Object Length -Sum).Sum",
            ]

        result = subprocess.check_output(
            command,
            text=True,
            env={**os.environ, "TARGET_PATH": str(self.objects_root)},
        )

        return int(result.strip() or 0)
