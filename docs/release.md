# Release and rollback

## Lab directory

[GitHub Pages](https://lab.kaizhang.org/skills-site/) serves the root of the `gh-pages` branch of `regulatory-genomics/skills-site`. Keep `.nojekyll` so that `.well-known` is served. The content and reviewed archive hashes live in `regulatory-genomics/agentic_skills`. The generator checkout must match the pinned Action in `.github/workflows/pages.yml`. The lab publishes separately from the fork workflow below.

Use a clean checkout of the collection and a fresh checkout of the hosting branch. From `agentic_skills` with the generator alongside it, build in an empty directory with Python 3.11:

```sh
BASE=https://lab.kaizhang.org/skills-site/
GEN=../skills-site
WORK=$(mktemp -d)
git clone --single-branch --branch gh-pages https://github.com/regulatory-genomics/skills-site.git "$WORK/pages"
PYTHONPATH="$GEN" uv run --frozen --project "$GEN" --python 3.11 python -P -m skills_site build --source . --out "$WORK/site" --base-url "$BASE" --skm
python3 scripts/review.py "$WORK/site" --check
python3 scripts/history.py "$WORK/site" "$WORK/pages" "$(git rev-parse HEAD)"
touch "$WORK/site/.nojekyll"
rsync -a --delete --exclude=.git/ "$WORK/site/" "$WORK/pages/"
git -C "$WORK/pages" status --short
```

Stop on any error. Inspect the staged site and commit it on `gh-pages` with the source revision in the message, then push normally. For rollback use the previous site tree and merge the current immutable archives with `scripts/history.py` before publishing a new commit. Check the HTTPS index, blob digests and both installers after deployment.

### Custom domain

Target: `skills.kaizhang.org`. The DNS administrator should point `skills` to `regulatory-genomics.github.io.` (CNAME, no path). Coordinate this with the [repository Pages settings](https://github.com/regulatory-genomics/skills-site/settings/pages) and verify domain ownership. Leave `lab.kaizhang.org` and the apex unchanged. Use the custom hostname in Pages, retain `CNAME` in the hosting branch, wait for the certificate and enforce HTTPS. Rebuild at `https://skills.kaizhang.org/` on a new source revision, update the entry and CLI defaults, links and reviewed `skm` digest, and recheck discovery and installs. Existing project locks contain absolute URLs; retain the old archives and check old URLs before switching clients.

## Forks using Actions

Push the reviewed `skills-site` commit to the repository referenced by `.github/workflows/pages.yml` and confirm that the Action can be fetched. Review the pinned `skills-site` action, then enable GitHub Pages with Actions as its source. The repository needs Pages, content and OIDC write permission for deployment. Pin the release executable separately. Build from a clean checkout with the final HTTPS site base. Inspect `python3 scripts/review.py dist` and confirm redistribution terms, examples and source commits before recording approved digests in `publish.json`. Rerun the build after every change. The fork's base changes the skm digest. Preview jobs never deploy. A manual main deployment requires the reviewed set to match exactly.

Check both the discovery URL and an actual `npx skills@1.13.0 add BASE --list`, run the two-site acceptance in `docs/compatibility.md`, and record the Actions run, source and pages-data revisions. Keep historical blobs and snapshots on pages-data. To recover, run the workflow with a reviewed earlier pages-data commit as rollback input. It merges retained blobs and snapshots before switching the public HTML and discovery index back. Never overwrite archived digests. A client rollback restores a reviewed lock and runs `skm sync`. Monitor Pages storage before republishing.
