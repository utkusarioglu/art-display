import zipfile

print("start")
with zipfile.ZipFile("dist/art.pyz") as z:
    for name in z.namelist():
        if any(package in name.lower() for package in ("requests", "pil", "bbcode")):
            print(name)
print("end")
