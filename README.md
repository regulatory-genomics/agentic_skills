# Skill Manifest

## Quick Start

Create a `skills.json` file at the root of your repository:

```json
{
  "$schema": "[https://example.com/schemas/skills.v1.json](https://example.com/schemas/skills.v1.json)",
  "version": "1",
  "defaults": {
    "dest": ".agents/skills"
  },
  "skills": {
    "code-reviewer": {
      "source": "[https://github.com/org/ai-skills.git](https://github.com/org/ai-skills.git)",
      "path": "skills/code-reviewer",
      "ref": "v1.2.0"
    },
    "sql-helper": {
      "source": "git@github.com:org/data-tools.git",
      "path": "prompts/sql-helper",
      "ref": "main",
      "dest": "tools/sql-helper"
    },
    "doc-writer": "git+[https://github.com/org/writing-skills.git//doc-writer?ref=v2.0.1](https://github.com/org/writing-skills.git//doc-writer?ref=v2.0.1)",
    "local-experiment": {
      "local": "../my-dev-skills/experiment"
    }
  }
}
```

## Manifest Specification (`skills.json`)

### Top-Level Fields

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `$schema` | `string` | No | URL to the JSON Schema for editor autocomplete and validation. |
| `version` | `string` | **Yes** | Specification version (currently `"1"`). |
| `defaults` | `object` | No | Default settings applied to all entries (e.g., `dest`). |
| `skills` | `object` | **Yes** | Map of unique skill names to skill definitions (object or URI string). |

### Skill Entry: Object Form

Use the object form for maximum clarity and full configuration:

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `source` | `string` | Conditional | Cloneable Git URL (HTTPS or SSH). Required unless `local` is set. |
| `path` | `string` | No | Subdirectory path inside the remote repository. Defaults to the repo root. |
| `ref` | `string` | No | Git branch, tag, or commit SHA. Defaults to the repository's default branch. |
| `dest` | `string` | No | Custom local install path. Defaults to `<defaults.dest>/<skill-name>`. |
| `local` | `string` | Conditional | Relative path to a local folder for development. Mutually exclusive with `source`. |

> **Why separate `source`, `path`, and `ref`?**
> Git URLs don't natively support subdirectories, and browser URLs (like `/tree/main/path`) break when branch names contain slashes (e.g., `feature/v2`). Keeping them separate avoids all ambiguity.

### Skill Entry: Shorthand URI Form

For compact single-line entries, any skill value can be a URI string using the `//` separator convention (popularized by Terraform and Kustomize):

```text
git+<repo-url>//<subpath>?ref=<branch|tag|sha>
```

**Examples:**
- **HTTPS:** `git+https://github.com/org/skills.git//skills/reviewer?ref=v1.2.0`
- **SSH:** `git+ssh://git@github.com/org/skills.git//skills/reviewer?ref=main`
- **Repo root (no subpath):** `git+https://github.com/org/my-skill.git?ref=a1b2c3d`

---

## Lockfile Specification (`skills.lock.json`)

When a tool installs or updates skills from `skills.json`, it should generate and update `skills.lock.json`. Commit this file to version control so every collaborator and CI run gets the exact same skill contents.

```json
{
  "version": "1",
  "skills": {
    "code-reviewer": {
      "source": "[https://github.com/org/ai-skills.git](https://github.com/org/ai-skills.git)",
      "path": "skills/code-reviewer",
      "ref": "v1.2.0",
      "commit": "8f3c2d1a9b0e4f5a6c7d8e9f0a1b2c3d4e5f6a7b",
      "integrity": "sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU="
    }
  }
}
```

| Field | Description |
| :--- | :--- |
| `commit` | Exact resolved Git commit SHA for the given `ref`. |
| `integrity` | SHA-256 hash of the fetched subdirectory contents to detect tampering or drift. |

*Note: Entries using `local` should be excluded from `skills.lock.json`.*

---

## How Resolution Works (For Tool Authors)

1. Read `skills.json` and parse each entry (object or `git+` shorthand URI).
2. If an entry uses `local`, symlink or copy the local directory directly.
3. For Git entries, fetch only the target subdirectory using a shallow partial clone and sparse checkout:
   ```bash
   git clone --depth 1 --filter=blob:none --sparse <source> <tmp-dir>
   git -C <tmp-dir> sparse-checkout set <path>
   git -C <tmp-dir> checkout <commit-or-ref>
   ```
4. Copy the contents of `<tmp-dir>/<path>` into `<dest>`.
5. Record the resolved commit SHA and directory integrity hash in `skills.lock.json`.

---
