apt-get update

apt-get install -y \
  python3 \
  python3-venv \
  build-essential \
  gcc \
  g++ \
  python3-dev \
  libjpeg-dev \
  zlib1g-dev \
  libwebp-dev \
  libfreetype6-dev

python3 -m venv /opt/build-env

cat requirements.txt
/opt/build-env/bin/pip install -r requirements.txt

/opt/build-env/bin/pyinstaller \
  --paths src/server \
  --add-data "src/server/app_storage/db/sql/queries:app_storage/db/sql/queries" \
  --add-data "src/server/static:static" \
  --name art \
  --onefile src/server/__main__.py
