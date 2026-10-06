---
title: Dimension reduction workflow for single-cell ATAC-seq data
description: Dimension reduction workflow for single-cell ATAC-seq data
---

# Dimension reduction workflow for single-cell ATAC-seq data

At this stage, feature selection should have already been done. If not, perform feature selection first.

## Dimension reduction

It is recommeded to use `sc.tl.spectral` to perform dimension reduction for scATAC-seq data.

For dataset with less than 1,000,000 cells, directly call `sc.tl.spectral(adata, weighted_by_sd=True)`.
For dataset larger than that, consider using `sc.tl.spectral(adata, weighted_by_sd=True, sample_size=100000)`, which uses nystrom to approximate the embedding.

Use all components when `weighted_by_sd=True` (this is the default). Otherwise, use the elbow method to select components.

## Batch correction

If batch label is available, perform batch correction using `sc.pp.mnc_correct` or `sc.pp.harmony`.
If you find potential batch labels, always confirm with the user which one to use.

Running batch integration globally can sometimes mistakenly merge or mix biologically distinct cell populations that share similar technical biases.
Use `groupby` when you want to perform batch correction independently on specific subsets of your data rather than globally across all cells at once.
This is desirable for large atlas-scale integration where complex batch effects apply to certain conditions or lineages differently. For example, you may want to correct for batch effects in individual organ tissues independently.

If `groupby` is not needed, you can use either `sc.pp.harmony` or `sc.pp.mnc_correct`. If `groupby` is provided, `sc.pp.mnc_correct` must always be used.

The batch-corrected embedding is stored in `.obsm`: `X_spectral_harmony` for `sc.pp.harmony` and `X_spectral_mnn` for `sc.pp.mnc_correct` (by default `use_rep + "_harmony"` / `use_rep + "_mnn"`).

### Assess batch correction performance

Use `sc.metrics.silhouette(adata, batch_key, use_rep=..., sample_size=10000, inplace=False)` to compute the mean silhouette width (batchASW) before and after batch correction, where `batch_key` is the `.obs` column containing the batch labels.

- Before correction, use the uncorrected embedding, e.g. `use_rep="X_spectral"`.
- After correction, use the batch-corrected embedding, e.g. `use_rep="X_spectral_harmony"` or `use_rep="X_spectral_mnn"`.

A decrease in the silhouette score indicates that batches are better mixed.
