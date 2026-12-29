# Agentic Skills

[Browse the directory](https://lab.kaizhang.org/skills-site/) · [Source notes](docs/sources.md)

Use `research-paper-writing` to revise a paper, `precellar-usage` to configure sequencing libraries, or `skm` to help your agent find and manage skills.

Each skill follows the open [Agent Skills specification](https://agentskills.io/specification). A `SKILL.md` file gives the skill a name, describes when to use it, and tells the agent what to do. Supporting files travel with the skill.

The directory uses the same **Agent Skills Discovery 0.2.0** schema as [Cloudflare](https://developers.cloudflare.com/.well-known/agent-skills/index.json) for its [`.well-known/agent-skills/index.json`](https://lab.kaizhang.org/skills-site/.well-known/agent-skills/index.json). Both Vercel `skills` and `skm` read this index to find skills and verify downloads against their SHA-256 digests.

Choose one installer per skill and run it in your project.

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
