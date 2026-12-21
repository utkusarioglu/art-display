from app_storage.storage import storage
from app_server.types import RequestHandlerInterface
import sys
from pathlib import Path

# import zipapp
# import io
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


# def build_pyz() -> bytes:
#     buffer = io.BytesIO()
#     zipapp.create_archive(Path("src/server"), target=buffer)
#     payload = buffer.getvalue()
#     filename = "dist/art.pyz"
#     print(filename, len(payload))
#     with open(filename, "wb") as f:
#         f.write(payload)
#     return payload


def get_pyz(handler: RequestHandlerInterface, query):
    if sys.argv[0].endswith(".pyz"):
        payload = Path(sys.argv[0]).read_bytes()
    else:
        payload = build_pyz()

    handler.send_response(200)
    handler.add_cors_headers()
    handler.send_header("Content-Type", "application/octet-stream")
    handler.end_headers()
    handler.wfile.write(payload)
