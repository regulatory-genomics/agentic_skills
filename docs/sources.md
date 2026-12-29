# Sources and publication review

Only publish entries whose redistribution rights and precise source have been reviewed. Local builds are previews. CI builds reviewed input from a clean checkout. `publish.json` is the release allowlist: store the archive digest from a reviewed preview next to each ID. A new digest requires a fresh review. Authorizing a public release also requires Pages permissions.

- `research-paper-writing`: adapted from [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills/tree/77e7c2c1ba06f7d71844873147665437a03aac1b). The reference files match this upstream revision. The package includes its [MIT notice](../research-paper-writing/LICENSE).
- `precellar` → `precellar-usage`: `https://github.com/regulatory-genomics/precellar.git` at `v0.6.0`, commit `b33ee4424213d99e0a1ca8ceec496a705aca55c5`, path `skills/precellar-usage`. The packaged skill includes the [MIT license](https://github.com/regulatory-genomics/precellar/blob/b33ee4424213d99e0a1ca8ceec496a705aca55c5/LICENSE) from this commit.
- `skm`: local first-party instructions. The publisher binds `references/index.json` to the site URL.

## Inactive external candidates

- `seqarc`: `https://github.com/regulatory-genomics/seqarc.git`, `skills/seqarc`, original `v0.2.0` lacks the entry. `0256ef8b1723260f2763cdf172b6c1e36c35ea80` is an unapproved candidate.
- `scATLAS`: `https://github.com/regulatory-genomics/scATLAS.git`, `skills/scATLAS`, original `main` returned HTTP 404 for anonymous access. Confirm the source and commit before reinstating.
