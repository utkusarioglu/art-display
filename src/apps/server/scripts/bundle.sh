apt-get update
apt-get install -y python3 python3-pip

pip install -r requirements.txt
pyinstaller \
  --paths src/server \
  --add-data "src/server/app_storage/db/sql/queries:app_storage/db/sql/queries" \
  --add-data "src/server/static:static" \
  --onefile src/server/__main__.py
