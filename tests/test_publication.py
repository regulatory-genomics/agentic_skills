import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = Path(".well-known/agent-skills/index.json")


class Publish(unittest.TestCase):
    def test_restore(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            history = root / "history"
            history.mkdir()
            for v in [b"a", b"b"]:
                site = root / v.decode()
                blob = hashlib.sha256(v).hexdigest()
                path = "blobs/" + blob + ".tar.gz"
                folder = site / INDEX.parent
                (folder / "blobs").mkdir(parents=True)
                (folder / path).write_bytes(v)
                (folder / "index.json").write_text(
                    json.dumps(
                        {
                            "skills": [
                                {
                                    "name": "hello",
                                    "url": "./" + path,
                                    "digest": "sha256:" + blob,
                                }
                            ]
                        }
                    )
                )
                subprocess.run(
                    [
                        sys.executable,
                        str(ROOT / "scripts/history.py"),
                        site,
                        history,
                        blob,
                    ],
                    check=True,
                )
                history = site
            self.assertEqual(len(list((site / INDEX.parent / "blobs").glob("*"))), 2)
            for v in [b"a", b"b"]:
                snapshot = (
                    site / "snapshots" / hashlib.sha256(v).hexdigest() / "index.json"
                )
                self.assertEqual(
                    (
                        snapshot.parent
                        / json.loads(snapshot.read_text())["skills"][0]["url"]
                    ).read_bytes(),
                    v,
                )
