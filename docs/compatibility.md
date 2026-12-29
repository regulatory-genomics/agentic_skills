# Compatibility record

Local test targets: Linux x86_64, Node 24, skills 1.13.0, Python 3.11+, Rust stable, and Chromium. The automated tests use separate user directories and local HTTP with a project path prefix. An OpenCode-compatible link is not evidence of a real model loading the skill.

| Client | Target | Invocation | Live session |
| --- | --- | --- | --- |
| OpenCode | `.agents/skills` | `@skm` | 2.6.7 standalone API returned an empty list for symlink, physical copy and native directory; conversation unverified |
| Claude Code | `.claude/skills` | `/skm` | CLI unavailable locally |
| Codex | `.agents/skills` | `$skm` | CLI unavailable locally |

Run `tests/e2e.py` with `--base`, `--fork` and `--cli`. In each live client ask for a writing skill, request a trial that reads `references/examples/abstract/template-a.md`, inspect the project for writes, then request project installation and invoke `research-paper-writing` directly. Check the displayed ID, source URL, version and scope before recording success. Confirm another checkout can run `sync` with only the lock. Keep private prompts out of test records.

## Local verification, 2026-12-29

`skills@1.13.0` installed a real sample with nested references under `/` and `/lab/`; it rejected a modified blob. Two installations of the `skm` entry from independently built sites pointed to their respective bases. Linux release `0.2.0` verified `agents-sdk` from Cloudflare and resolved the `precellar` tag `v0.6.0` to the known 29-file inventory. The cold restore test removed the index before re-fetching the old blob. Browser QA covered keyboard search, details, copying and overflow at 390 and 1280 CSS pixels. macOS, GitHub-hosted runners and public Pages remain unverified.
