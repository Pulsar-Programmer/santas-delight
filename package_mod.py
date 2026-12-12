"""Build both standalone packs and a Fabric mod with bundled client assets."""

import json
import shutil
import subprocess
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

config = json.loads(Path("beet.json").read_text())
version = config["version"]
base = Path("build") / f"santas_delight_{version}"
packs = [Path(f"{base}_{kind}_pack") for kind in ("data", "resource")]
for pack in packs:
    if pack.exists():
        shutil.rmtree(pack)
subprocess.run(["beet", "build"], check=True)
metadata = {
    "schemaVersion": 1,
    "id": "mr_santas_delight",
    "version": version,
    "name": "Santa's Delight (Unofficial 26.4 Port)",
    "authors": [config["author"]],
    "description": config["description"],
    "license": "MIT",
    "icon": "pack.png",
    "environment": "*",
    "contact": {"sources": "https://github.com/Pulsar-Programmer/santas-delight"},
    "depends": {"minecraft": "26.4", "fabric-api": "*", "java": ">=25"},
}
with ZipFile(f"{base}_fabric.jar", "w", ZIP_DEFLATED) as jar:
    jar.writestr("fabric.mod.json", json.dumps(metadata, indent=2))
    jar.write("LICENSE")
    jar.write("src/pack.png", "pack.png")
    for pack in packs:
        with ZipFile(f"{pack}.zip", "w", ZIP_DEFLATED) as archive:
            archive.write("LICENSE")
            for path in sorted(pack.rglob("*")):
                if path.is_file():
                    relative = path.relative_to(pack)
                    archive.write(path, relative)
                    if relative.parts[0] in ("assets", "data"):
                        jar.write(path, relative)
