from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
import sys
from pathlib import Path
import subprocess
from pathlib import Path


def build_pyz() -> bytes:
    script = Path("scripts/build.ps1")

    subprocess.run(
        ["powershell", "-ExecutionPolicy", "Bypass", "-File", str(script)],
        check=True,
        cwd=Path.cwd(),
    )

    filename = "dist/art.pyz"
    payload = Path(filename).read_bytes()
    print(filename, len(payload))
    with open(filename, "wb") as f:
        f.write(payload)
    return payload


def get_pyz(handler: RequestHandlerInterface, query):
    if sys.argv[0].endswith(".pyz"):
        pyz_type = "copy"
        payload = Path(sys.argv[0]).read_bytes()
    else:
        pyz_type = "build"
        payload = build_pyz()
    storage.save_event(
        "server/response",
        path=handler.path,
        pyz_type=pyz_type,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/octet-stream")
    handler.end_headers()
    handler.wfile.write(payload)


def get_log(handler: RequestHandlerInterface, query):
    try:
        with open("art.log", "r") as f:
            payload = f.read().encode("utf-8")
    except Exception as e:
        handler.send_response(404)
        handler.add_cors_headers()
        handler.send_header("Content-Type", "text/plain")
        handler.end_headers()
        handler.wfile.write(str(e).encode("utf-8"))
        return

    storage.save_event(
        "server/response",
        path=handler.path,
        client=handler.get_client(),
    )
    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "text/plain")
    handler.end_headers()
    handler.wfile.write(payload)
