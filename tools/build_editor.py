from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
output = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as temp:
    stage = Path(temp) / "editor"
    shutil.copytree(root / "editor", stage)
    shutil.copyfile(root / "catalog.json", stage / "catalog.json")
    for package in json.loads((root / "catalog.json").read_bytes()):
        slug = package["slug"]
        dest = stage / "packages" / slug
        dest.mkdir(parents=True)
        for name in (slug + ".blyx", "README.md"):
            shutil.copyfile(root / "packages" / slug / name, dest / name)
    shutil.copyfile(root / "packages/edition_review/assets/LICENSE-LUCIDE", stage / "LICENSE-LUCIDE")
    cli = shutil.which("vsce.cmd") or shutil.which("vsce")
    if not cli:
        raise SystemExit("Install @vscode/vsce to package the editor")
    subprocess.run([cli, "package", "--no-dependencies", "--out", str(output)], cwd=stage, check=True)
