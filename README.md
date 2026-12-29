# Agentic Skills

[Browse the directory](https://lab.kaizhang.org/skills-site/) · [Discovery index](https://lab.kaizhang.org/skills-site/.well-known/agent-skills/index.json) · [Source notes](docs/sources.md)

Use the writing skill to revise a paper, `precellar-usage` to work with sequencing library configurations, or `skm` to help your agent find and manage skills. Choose one installer per skill and run it in your project.

## Install with Vercel skills

With Node.js 24 and npm, install directly from GitHub:

```sh
npx skills@1.13.0 add regulatory-genomics/agentic_skills --skill research-paper-writing
```

Choose your agent when prompted. Add `-g` for a personal install. The [published directory](https://lab.kaizhang.org/skills-site/) also includes skills from other repositories, such as `precellar-usage`:

```sh
npx skills@1.13.0 add https://lab.kaizhang.org/skills-site/ --list
npx skills@1.13.0 add https://lab.kaizhang.org/skills-site/ --skill precellar-usage
```

## Try, install and restore with skm

Install the [skm CLI](https://github.com/regulatory-genomics/skm) once with stable Rust and Git. If you already use an older `skm`, follow the [side-by-side instructions](https://github.com/regulatory-genomics/skm/blob/main/docs/install.md) and run `skm-next` below.

```sh
cargo install --locked --git https://github.com/regulatory-genomics/skm.git skm
```

In a Git project, `use` prints the verified `SKILL.md` path for a trial. `add` installs the skill and writes `skills.lock.json`. Commit that lock so a teammate can restore the same files with `sync`.

```sh
export SKM_INDEX=https://lab.kaizhang.org/skills-site/
skm search writing
skm use research-paper-writing --json
skm add research-paper-writing
skm list
skm sync
```

For a Git version, start in a fresh project and choose a branch, tag or commit:

```sh
skm add --git https://github.com/regulatory-genomics/agentic_skills.git --path research-paper-writing --ref main
```

For agent-assisted discovery, install the [skm entry skill](skm/SKILL.md) with `npx skills@1.13.0 add regulatory-genomics/agentic_skills --skill skm`. It supplies instructions for using the CLI. Try asking: “Find a skill for editing my abstract and try it without installing it.” [Client compatibility](docs/compatibility.md).

## Local preview

With the `skills-site` checkout next to this repository, run `python3 scripts/local_preview.py`. Open `http://127.0.0.1:47822/` or try `skm-next search writing --index http://127.0.0.1:47822/`. If you already have the legacy `skm`, use `skm-next` for the new client commands displayed on the site.

## Publish a collection

Add `<id>/SKILL.md` at the root with a matching lowercase name, a short description, and any supporting files in that folder. Add external repositories in `plugins.json` by HTTPS Git source, relative folder, and full commit. No need to maintain the website or discovery JSON by hand. The `skm` entry receives the site's base at build time.

For a local preview from a checkout of skills-site, point `COLLECTION` at the full path of this repository:

```sh
uv run --frozen python -m skills_site build --source "$COLLECTION" --out dist --base-url http://127.0.0.1:8000/ --skm
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

[Source review](docs/sources.md) · [Release and rollback](docs/release.md). The site base can be a project-prefixed URL. Domain-root discovery requires an independent origin.
