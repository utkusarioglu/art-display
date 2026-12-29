apt-get update
# apt-get install -y python3 python3-pip

# cat requirements.txt
# pip install -r requirements.txt

# pyinstaller \
#   --paths src/server \
#   --add-data "src/server/app_storage/db/sql/queries:app_storage/db/sql/queries" \
#   --add-data "src/server/static:static" \
#   --onefile src/server/__main__.py

apt-get install -y python3 python3-venv

python3 -m venv /opt/build-env

cat requirements.txt
/opt/build-env/bin/pip install -r requirements.txt

# /opt/build-env/bin/pip install pyinstaller

/opt/build-env/bin/pyinstaller \
  --paths src/server \
  --add-data "src/server/app_storage/db/sql/queries:app_storage/db/sql/queries" \
  --add-data "src/server/static:static" \
  --onefile src/server/__main__.py
