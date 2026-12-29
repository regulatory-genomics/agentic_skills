"""Expose proposed digests for review; require an exact reviewed release set."""

import json
import sys
from pathlib import Path

site = Path(sys.argv[1])
index = site / ".well-known/agent-skills/index.json"
items = json.loads(index.read_text())["skills"]
actual = {entry["name"]: entry["digest"] for entry in items}
print(json.dumps(actual, sort_keys=True, indent=2))
if "--check" in sys.argv:
    approved = json.loads(Path("publish.json").read_text())
    if not actual or actual != approved:
        raise SystemExit(
            "Release differs from reviewed publish.json. See docs/sources.md."
        )
    for path in site.rglob("*"):
        if path.is_symlink() or any(
            c.startswith(".") and c != ".well-known"
            for c in path.relative_to(site).parts
        ):
            raise SystemExit(f"Unexpected public file: {path}")
