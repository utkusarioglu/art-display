import logging
from pythonjsonlogger.json import JsonFormatter

handler = logging.FileHandler("art.log")
handler.setFormatter(JsonFormatter())

logger = logging.getLogger()
logger.addHandler(handler)
logger.setLevel(logging.INFO)

logger.info("Application started")

logger.info(
    "Request processed",
    extra={
        "method": "GET",
        "path": "/api/stats",
        "status": 200,
        "duration_ms": 12,
    },
)
