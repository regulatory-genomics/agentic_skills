"""Merge immutable blobs and snapshots into a fresh Pages build."""

import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

INDEX = Path(".well-known/agent-skills/index.json")


def merge(site, previous, revision):
    if not re.fullmatch("[0-9a-f]{40,64}", revision):
        raise ValueError("expected source commit")
    for folder in (INDEX.parent / "blobs", Path("snapshots")):
        old = previous / folder
        if old.is_symlink():
            raise ValueError("linked history")
        for path in old.rglob("*"):
            if path.is_symlink():
                raise ValueError("linked history")
            if not path.is_file():
                continue
            rel = path.relative_to(old)
            if folder.name == "blobs":
                if (
                    rel.as_posix()
                    != hashlib.sha256(path.read_bytes()).hexdigest() + ".tar.gz"
                ):
                    raise ValueError("history digest mismatch")
            elif not re.fullmatch("[0-9a-f]{40,64}/index.json", rel.as_posix()):
                raise ValueError("unexpected snapshot")
            dest = site / folder / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists():
                shutil.copyfile(path, dest)
    doc = json.loads((site / INDEX).read_bytes())
    for row in doc["skills"]:
        file = INDEX.parent / row["url"]
        if (
            "sha256:" + hashlib.sha256((site / file).read_bytes()).hexdigest()
            != row["digest"]
        ):
            raise ValueError("new digest mismatch")
        row["url"] = "../../" + file.as_posix()
    target = site / "snapshots" / revision / "index.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(doc, indent=2, sort_keys=True) + "\n"
    if target.exists() and target.read_text() != data:
        raise ValueError("snapshot already exists with another inventory")
    target.write_text(data)
    print(
        "Public bytes:", sum(p.stat().st_size for p in site.rglob("*") if p.is_file())
    )


if __name__ == "__main__":
    merge(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3])
