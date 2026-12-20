import argparse
from hashlib import file_digest
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

parser = argparse.ArgumentParser(description="Restore the original TriFusion dataset from release assets.")
parser.add_argument("downloads", type=Path, help="Directory with all downloaded release parts")
parser.add_argument("destination", type=Path, help="New directory for the extracted dataset")
args = parser.parse_args()
manifest = json.loads(Path(__file__).with_name("manifest.json").read_text(encoding="utf-8"))

def verify(path, expected):
    if path.stat().st_size != expected["bytes"]:
        raise ValueError(f"Unexpected size: {path}")
    with path.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    if digest != expected["sha256"]:
        raise ValueError(f"SHA-256 mismatch: {path}")

for archive in manifest["archives"]:
    for part in archive["parts"]:
        verify(args.downloads / part["name"], part)

args.destination.mkdir()
with TemporaryDirectory(dir=args.destination.parent) as staging:
    for archive in manifest["archives"]:
        archive_path = Path(staging) / archive["name"]
        parts = archive["parts"]
        if len(parts) == 1:
            archive_path = args.downloads / parts[0]["name"]
        else:
            with archive_path.open("wb") as stream:
                for part in parts:
                    with (args.downloads / part["name"]).open("rb") as source:
                        shutil.copyfileobj(source, stream, 1024**2)
            verify(archive_path, archive)
        subprocess.run(["tar", "-xf", str(archive_path), "-C", str(args.destination)], check=True)
        for entry in archive["files"]:
            verify(args.destination / entry["path"], entry)
        if archive_path.parent == Path(staging):
            archive_path.unlink()
print(f"Verified {manifest['file_count']} files in {args.destination}")
