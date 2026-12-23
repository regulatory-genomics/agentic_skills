---
title: Cell integration and label transfer workflow
description: Reference mapping and label transfer with CCA and anchor-based transfer
---

# Cell integration and label transfer workflow

Use this workflow to annotate a query dataset by transferring information from
a well-annotated reference dataset. It works across modalities (e.g., an annotated scRNA-seq
reference with a scATAC-seq query).

## When to use

- A well-annotated reference dataset exists with the same cell types as the query.
- The reference and query come from the same modality, or from different
  modalities (e.g., scRNA-seq reference, scATAC-seq query).

## Workflow

1. Preprocess the reference and the query independently following steps 1-2 of
   the `Single-file workflow` in SKILL.md.
2. Perform dimension reduction on each dataset to get: `emb_ref` and `emb_query`. Dimension reduction
   should be carried out with the original features. For example, for ATAC-seq you should the tile matrix
   or peak matrix. Do not use gene activity matrix for ATAC-seq data.
3. If the reference and the query share the same feature space, then proceed to the next step. Otherwise,
   transform the query into a new feature space. For example, you can compute gene activity matrix for ATAC-seq
   data when aligning to RNA-seq data.
4. Compute a joint co-embedding with CCA. The inputs `x_ref` and
   `x_query` are scipy CSR matrices (one row per cell of the reference and the query,
   respectively). `x_ref` and `x_query` share the same features and should be subsetted using selected features from reference.

   ```python
   res = sc.tl.cca(x_ref, x_query, n_comps=30, random_state=0)
   ```

   - `res.coemb_x`: reference co-embedding, shape `(n_ref, n_comps)`.
   - `res.coemb_y`: query co-embedding, shape `(n_query, n_comps)`.
   - `res.s`: singular values; use the elbow of `res.s` to pick `n_comps`.

4. Fit the anchor model on the co-embeddings:

   ```python
   model = sc.AnchorModel(res.coemb_x, res.coemb_y, emb_query=emb_query)
   ```

   Optional parameters: `k_anchor=5`, `k_score=30`, `k_weight=100`, `sigma=1.0`.

5. Transfer reference values onto the query cells:

   ```python
   scores, categories = model.transfer(cell_type_labels)
   ```

   - For categorical labels (a list of strings, one per reference cell), the
     `scores` is a `(n_query, n_categories)` matrix whose rows sum to ~1.
     `categories` lists the column labels, sorted lexicographically.
   - For continuous values (a 2-D float64 array of shape `(n_ref, m)`), the
     `scores` is a `(n_query, m)` array and `categories` is `None`.

6. Assign labels: take the argmax of each row and report the row maximum as
   the transfer confidence. 

7. Assess anchor quality with `model.anchors`, a polars DataFrame with columns
   `ref_idx`, `query_idx`, and `score` (scores in [0, 1]). A score
   distribution concentrated near 0 indicates poor reference-query alignment;
   in that case re-examine the reference or the preprocessing steps.

8. Add the following information to query AnnData object:
   ```python
   query.obs['label_transferred'] = assigned
   query.obs['label_confidence'] = confidence
   ```

## Anti-patterns

- Do NOT pass co-embeddings with different numbers of columns; the reference
  and query co-embeddings must share the same dimension.
- Do NOT set `k_score` larger than the number of reference or query cells; on
  small datasets every anchor pair then shares all neighbors, the anchor
  scores degenerate to a constant, and the transfer falls back to a uniform
  weighting. For small datasets use a smaller value, e.g. `k_score=5`.
- Do NOT rely on bit-reproducible results; the underlying nearest-neighbor
  search varies slightly between runs. Set `random_state` in `sc.tl.cca` for
  reproducibility of the co-embedding itself.
- Do NOT pass a label list whose length differs from the number of reference
  cells (rows of `coemb_ref`).
- Do NOT transfer labels from a reference whose cell types are absent in the
  query; unrepresented query populations will be mislabeled by the argmax.

## Example

```python
import numpy as np
import scatlas as sc

# ref_emb: (n_ref, d) reference embedding, query_emb: (n_query, d) query embedding
res = sc.tl.cca(x_ref, x_query, n_comps=30)
model = sc.AnchorModel(res.coemb_x, res.coemb_y, emb_query=query_emb)

labels = ref.obs["cell_type"].to_list()
scores, categories = model.transfer(labels)

assigned = [categories[i] for i in scores.argmax(axis=1)]
confidence = scores.max(axis=1)
```
