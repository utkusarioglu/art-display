.venv/scripts/activate
pyinstaller `
  --paths src/server `
  --add-data "src/server/app_storage/db/sql/queries:app_storage/db/sql/queries" `
  --add-data "src/server/static:static" `
  --onefile src/server/__main__.py
dist/__main__.exe
