"""Exercise decoration placement in a disposable vanilla GameTest world."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

names = sorted(
    p.name
    for p in Path("src/data/santas_delight/function/decoration").iterdir()
    if p.is_dir()
)
with tempfile.TemporaryDirectory() as tmp:
    packs = Path(tmp) / "packs"
    packs.mkdir()
    (packs / "santa.zip").write_bytes(
        (
            Path("build")
            / (
                "santas_delight_"
                + json.loads(Path("beet.json").read_text())["version"]
                + "_data_pack.zip"
            )
        ).read_bytes()
    )
    probe = packs / "probe"
    tags = probe / "data/minecraft/tags/function"
    funcs = probe / "data/probe/function"
    tags.mkdir(parents=True)
    funcs.mkdir(parents=True)
    (probe / "pack.mcmeta").write_text(
        json.dumps(
            {"pack": {"description": "test", "min_format": 129, "max_format": 129}}
        )
    )
    (tags / "load.json").write_text('{"values":["probe:load"]}')
    (funcs / "load.mcfunction").write_text(
        "function santas_delight:install\nforceload add 0 0 31 15\nschedule function probe:run 8t\n"
    )
    commands = ["fill 0 69 3 30 69 7 stone", "fill 0 70 4 30 70 4 stone"]
    for i, name in enumerate(names):
        tag = f"santas_delight.decoration.{name}"
        commands += [
            f'summon item_frame {2+i*3} 70 5 {{Tags:["{tag}.create"],Facing:3b,Invisible:1b,Pos:[{2+i*3}.0d,70.0d,5.0d],block_pos:[I;{2+i*3},70,5]}}',
            f"function santas_delight:decoration/{name}/tick",
            f"execute if entity @e[type=item_display,tag={tag}.display] if entity @e[type=interaction,tag={tag}.interaction] run say PASS {name}",
        ]
    (funcs / "run.mcfunction").write_text("\n".join(commands))
    result = subprocess.run(
        [
            "java",
            "-DbundlerMainClass=net.minecraft.gametest.Main",
            "-jar",
            str(Path(sys.argv[1]).resolve()),
            "--packs",
            str(packs),
            "--universe",
            str(Path(tmp) / "world"),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=120,
        cwd=tmp,
    )
    print(result.stdout)
    result.check_returncode()
    if "/ERROR]" in result.stdout or any(
        f"PASS {name}" not in result.stdout for name in names
    ):
        sys.exit("Decoration smoke test failed")
