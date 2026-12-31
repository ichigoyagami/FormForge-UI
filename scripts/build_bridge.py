"""Package the supplied SculptForge Blender Bridge as an independent extension."""
from pathlib import Path
import zipfile
import argparse
import tomllib

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "companions" / "sculptforge_bridge"
VERSION = tomllib.loads((SRC / "blender_manifest.toml").read_text())["version"]

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--output", default=f"sculptforge_bridge-{VERSION}.zip")
    args = p.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(SRC.iterdir()):
            if not path.is_file() or path.suffix not in (".py", ".toml") and path.name != "LICENSE":
                continue
            if path.suffix == ".py":
                compile(path.read_text(encoding="utf-8"), str(path), "exec")
            info = zipfile.ZipInfo(path.name, (2026, 12, 31, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(output) as archive:
        assert archive.testzip() is None
    print(output)
