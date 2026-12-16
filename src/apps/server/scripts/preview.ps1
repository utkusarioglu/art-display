scripts/build

Push-Location dist
try
{
  ../.venv/scripts/python art.pyz
}
finally
{
  Pop-Location
}
