# Agentic Skills interfaces

The content repository owns the top-level skill directories, `plugins.json` (Git pins), `publish.json` (reviewed releases) and deployment. The separate `skills-site` action generates public HTML, discovery JSON and immutable archives. The independent `skm` client manages trials, native directories and locks. A Git source can be pinned directly when its history is needed. Artifact Hub remains an optional future upstream.

Public names come from skill directories, so the `precellar` authoring key resolves to `precellar-usage`. The public contract is `.well-known/agent-skills/index.json` with `type`, `name`, `description`, `url` and `digest`. Clients verify the downloaded bytes. Portable project locks additionally record the inventory of installed files. The [implementation plan](plans/2026-12-29-agent-skills/plan.md) documents the boundaries and checks.
