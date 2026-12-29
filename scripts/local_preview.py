"""Build and serve a local collection with its sibling skills-site checkout."""

import argparse
import subprocess
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=47822)
    p.add_argument("--build-only", action="store_true")
    args = p.parse_args()
    root = Path(__file__).resolve().parents[1]
    site = root.parent / "skills-site"
    out = root / "dist"
    base = f"http://127.0.0.1:{args.port}/"
    subprocess.run(
        [
            "uv",
            "run",
            "--frozen",
            "python",
            "-m",
            "skills_site",
            "build",
            "--source",
            str(root),
            "--out",
            str(out),
            "--base-url",
            base,
            "--skm",
        ],
        cwd=site,
        check=True,
    )
    if not args.build_only:
        with ThreadingHTTPServer(
            ("127.0.0.1", args.port), partial(SimpleHTTPRequestHandler, directory=out)
        ) as server:
            print(base, flush=True)
            server.serve_forever()
