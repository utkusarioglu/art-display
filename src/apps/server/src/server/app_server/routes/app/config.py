from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
from importlib.resources import files
import os
import datetime
from pathlib import Path
import tomllib
import shutil
from app_logger import logger

spa = files("static")

CONFIG_FILE_NAME = "config.toml"
OLD_CONFIG_PATH = ".old"


def get_app_config(handler: RequestHandlerInterface, query):
    logger.info(
        "Server response",
        extra={
            "path": handler.path,
            "client": handler.get_client(),
        },
    )
    with open("config.toml", "r") as f:
        payload = f.read().encode("utf-8")
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/toml")
    handler.end_headers()
    handler.wfile.write(payload)


def post_app_config(handler: RequestHandlerInterface, query):
    body_text = handler.get_body_text()
    if body_text is None:
        logger.error(
            "Server response",
            extra={
                "path": handler.path,
                "client": handler.get_client(),
                "error": "Empty body text",
            },
        )
        handler.send_response(400)
        handler.add_cors_headers()
        handler.end_headers()
        return
    try:
        tomllib.loads(body_text)
    except Exception as e:
        logger.error(
            "Server response",
            extra={
                "path": handler.path,
                "client": handler.get_client(),
                "error": e,
                "body_text": body_text,
            },
        )
        handler.send_response(400)
        handler.add_cors_headers()
        handler.end_headers()
        return

    try:
        now = datetime.datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
        os.makedirs(OLD_CONFIG_PATH, exist_ok=True)
        source = Path(CONFIG_FILE_NAME)
        if source.exists():
            dest = Path(f"{OLD_CONFIG_PATH}/config.{now}")
            shutil.move(source, dest)
    except Exception as e:
        logger.error(
            "Config move failed, aborting",
            extra={
                "path": handler.path,
                "client": handler.get_client(),
                "error": e,
                "body_text": body_text,
            },
        )
        handler.send_response(500)
        handler.add_cors_headers()
        handler.end_headers()
        return
    with open(CONFIG_FILE_NAME, "w") as f:
        f.write(body_text)
    logger.error(
        "Server response",
        extra={
            "path": handler.path,
            "client": handler.get_client(),
            "body_text": body_text,
        },
    )
    handler.send_response(201)
    handler.add_cors_headers()
    handler.end_headers()
