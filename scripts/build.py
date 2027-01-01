"""Reproducible FormForge installable extension builder (Python 3.11+)."""
from pathlib import Path
import argparse
import hashlib
import shutil
import tempfile
import zipfile

EXPECTED = "2f82717341ca023738f05fdc51999414f2489881b536b7af454d8085ee600c54"
ROOT = Path(__file__).resolve().parents[1]

def build(source, output):
    source, output = Path(source), Path(output)
    with source.open("rb") as fp:
        if hashlib.file_digest(fp,"sha256").hexdigest() != EXPECTED:
            raise SystemExit("Wrong upstream ZIP: expected Maya Workflow Kit v0.35.1 official release")
    with tempfile.TemporaryDirectory() as tmp:
        staging = Path(tmp)/"formforge"
        shutil.copytree(ROOT/"extension", staging)
        kit = staging/"maya_workflow_kit"
        kit.mkdir()
        with zipfile.ZipFile(source) as archive:
            for member in archive.infolist():
                target=(kit/member.filename).resolve()
                if not target.is_relative_to(kit.resolve()):
                    raise ValueError("Unsafe upstream archive entry")
            archive.extractall(kit)
        shutil.copytree(ROOT/"overlay", staging, dirs_exist_ok=True)
        output.parent.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(output,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
            for path in sorted(staging.rglob("*")):
                if path.is_file() and "__pycache__" not in path.parts:
                    info=zipfile.ZipInfo(path.relative_to(staging).as_posix(),date_time=(2026,12,28,0,0,0))
                    info.compress_type=zipfile.ZIP_DEFLATED
                    archive.writestr(info,path.read_bytes(),compresslevel=9)
        with zipfile.ZipFile(output) as archive:
            assert archive.testzip() is None
        print(output)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--upstream",required=True,help="Official Maya Workflow Kit v0.35.1 ZIP")
    parser.add_argument("--output",default="FormForge-UI-v0.97.0.zip")
    args=parser.parse_args()
    build(args.upstream,args.output)
