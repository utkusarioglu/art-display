$Env:PYTHONPATH = $pwd
.venv/scripts/activate
python -m zipapp src/server -o .dist/art-display-server.pyz
