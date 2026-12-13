$Env:PYTHONPATH = $pwd
.venv/scripts/activate
python -m zipapp src -o .dist/art-display-server.pyz
