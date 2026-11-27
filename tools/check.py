"""Build and run the release examples in disposable Blyx projects."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def check_package(item, compiler):
    slug = item["slug"]
    with tempfile.TemporaryDirectory(prefix="blyx-workbench-") as scratch:
        project = Path(scratch)
        shutil.copytree(ROOT / "packages" / slug, project / "vendor" / slug)
        for suite in ("examples", "checks"):
            source = ROOT / suite / slug
            shutil.copyfile(source / "main.blyx", project / "main.blyx")
            result = subprocess.run([compiler, "native-run", "main.blyx"], cwd=project,
                                    capture_output=True, text=True, timeout=120)
            expected = (source / "expected.txt").read_text(encoding="utf-8")
            if result.returncode or result.stdout != expected:
                raise RuntimeError(f"{slug}/{suite} returned {result.returncode}\n{result.stderr}\n{result.stdout[:800]}")
            if suite == "examples" and item["kind"] == "framework":
                for argv, status, output in [(item["replay"], 0, [s for s in expected.splitlines() if s != "reject"]),
                                              (["unknown", "0"], 1, ["reject"]), (["incomplete"], 2, [])]:
                    run = subprocess.run([compiler, "native-run", "main.blyx", "--", *argv],
                                         cwd=project, capture_output=True, text=True, timeout=120)
                    if run.returncode != status or run.stdout.splitlines() != output:
                        raise RuntimeError(f"{slug} CLI replay failed: {run.stderr} {run.stdout}")
    return slug

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compiler", default="blyxc")
    parser.add_argument("--package", help="Only check this package ID")
    parser.add_argument("--jobs", default=3, type=int)
    args = parser.parse_args()
    compiler = shutil.which(args.compiler)
    if not compiler:
        parser.error("Install blyxc or pass --compiler with its absolute path")
    catalog = json.loads((ROOT / "catalog.json").read_bytes())
    selected = [p for p in catalog if not args.package or p["slug"] == args.package]
    if not selected:
        parser.error("Unknown package")
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for n, slug in enumerate(pool.map(lambda p: check_package(p, str(Path(compiler).resolve())), selected), 1):
            if n % 25 == 0 or n == len(selected):
                print(f"Passed {n}/{len(selected)} packages", flush=True)
