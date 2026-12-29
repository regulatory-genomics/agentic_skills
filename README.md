# Agentic Skills

A forkable collection of Agent Skills. The repository holds instructions and pins. [skills-site](https://github.com/regulatory-genomics/skills-site) builds an HTML directory and `.well-known/agent-skills/index.json`. [skm](https://github.com/regulatory-genomics/skm) can try a skill or restore a project lock.

## Local preview

With the `skills-site` checkout next to this repository, run `python3 scripts/local_preview.py`. Open `http://127.0.0.1:47822/` or try `skm-next search writing --index http://127.0.0.1:47822/`. If you already have the legacy `skm`, use `skm-next` for the new client commands displayed on the site.

## Use a published collection

Set `BASE` to the full site URL, including the repository path for project Pages. The initial site is pending publication. With Node 24:

```sh
npx skills@1.13.0 add "$BASE" --list
npx skills@1.13.0 add "$BASE" --skill skm -g
```

The entry supplies instructions. Install the separate client for project locks. With the new client available as `skm-next`:

```sh
skm-next search writing --index "$BASE"
skm-next use research-paper-writing --index "$BASE" --json
skm-next add research-paper-writing --index "$BASE"
skm-next sync --offline
```

Try `@skm` in OpenCode, `/skm` in Claude Code, or `$skm` in Codex. Ask it to try a writing skill first and save it to the project only if useful. Use one installer for each target. [Compatibility](docs/compatibility.md).

## Publish a collection

Add `<id>/SKILL.md` at the root with a matching lowercase name, a short description, and any supporting files in that folder. Add external repositories in `plugins.json` by HTTPS Git source, relative folder, and full commit. No need to maintain the website or discovery JSON by hand. The `skm` entry receives the site's base at build time.

For a local preview from a checkout of skills-site, point `COLLECTION` at the full path of this repository:

```sh
uv run --frozen python -m skills_site build --source "$COLLECTION" --out dist --base-url http://127.0.0.1:8000/ --skm
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

[Source review](docs/sources.md) · [Release and rollback](docs/release.md). The site base can be a project-prefixed URL. Domain-root discovery requires an independent origin.
