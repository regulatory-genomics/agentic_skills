"""Verify two independent sites and the installed CLI, using disposable state."""

import argparse
import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import urlopen


def get(url):
    with urlopen(url, timeout=20) as response:
        return response.read()


def check(root, binary, installer):
    root = root.rstrip("/") + "/"
    index = root + ".well-known/agent-skills/index.json"
    entries = json.loads(get(index))["skills"]
    assert any(x["name"] == "skm" for x in entries)
    for entry in entries:
        data = get(urljoin(index, entry["url"]))
        assert entry["digest"] == "sha256:" + hashlib.sha256(data).hexdigest()
        page = get(root + "skills/" + entry["name"] + "/").decode()
        assert root in page and "--skill " + entry["name"] in page
    with tempfile.TemporaryDirectory() as d:
        work = Path(d)
        user = work / "user"
        user.mkdir()
        project = work / "project"
        project.mkdir()
        client = work / "external"
        client.mkdir()
        env = {
            **os.environ,
            "HOME": str(user),
            "XDG_DATA_HOME": str(user / "objects"),
            "DISABLE_TELEMETRY": "1",
            "CI": "1",
        }

        def run(*args):
            r = subprocess.run(
                [binary, *args, "--index", root, "--json"],
                env=env,
                check=False,
                cwd=project,
                capture_output=True,
                text=True,
                timeout=60,
            )
            assert not r.returncode, (args, r.stdout, r.stderr)
            return json.loads(r.stdout)["result"]

        def verify(folder):
            assert (
                json.loads((folder / "references/index.json").read_text())["index"]
                == root
            )
            assert "references/index.json" in (folder / "SKILL.md").read_text()

        assert run("search", "skm")["skills"]
        verify(Path(run("use", "skm")["base_dir"]))
        assert not list(project.iterdir())
        run("add", "skm", "--agent", "opencode", "--agent", "claude-code")
        for agent in [".agents", ".claude"]:
            verify(project / agent / "skills/skm")
        first = (project / "skills.lock.json").read_bytes()
        run("sync", "--offline")
        assert (project / "skills.lock.json").read_bytes() == first
        if any(x["name"] == "research-paper-writing" for x in entries):
            trial = Path(run("use", "research-paper-writing")["base_dir"])
            assert (trial / "references/examples/abstract/template-a.md").stat().st_size
            assert (project / "skills.lock.json").read_bytes() == first
        if any(x["name"] == "precellar-usage" for x in entries):
            trial = run("use", "precellar-usage")
            assert (
                len(list((Path(trial["base_dir"]) / "templates").glob("*.yaml"))) == 23
            )
        run("remove", "skm")
        assert not (project / ".agents/skills/skm").is_symlink()
        cmd = [installer] if installer else ["npx", "--yes", "skills@1.13.0"]
        subprocess.run(
            cmd + ["add", root, "--skill", "skm", "--agent", "opencode", "-y"],
            cwd=client,
            env=env,
            check=True,
            capture_output=True,
            timeout=60,
        )
        verify(client / ".agents/skills/skm")
    print(
        "OK:",
        root,
        len(entries),
        "verified entries, trial, native links, lock replay, external installer",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--fork", required=True)
    parser.add_argument("--cli", required=True, type=Path)
    parser.add_argument("--installer")
    args = parser.parse_args()
    assert args.base != args.fork
    for origin in (args.base, args.fork):
        check(origin, args.cli.resolve(), args.installer)
