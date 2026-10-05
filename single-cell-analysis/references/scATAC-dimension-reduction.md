---
title: Dimension reduction workflow for single-cell ATAC-seq data
description: Dimension reduction workflow for single-cell ATAC-seq data
---

# Dimension reduction workflow for single-cell ATAC-seq data

At this stage, feature selection should have already been done. If not, perform feature selection first.

## Dimension reduction

It is recommeded to use `sc.tl.spectral` to perform dimension reduction for scATAC-seq data.

For dataset with less than 1,000,000 cells, directly call `sc.tl.spectral(adata, weighted_by_sd=True)`.
For dataset larger than that, consider using `sc.tl.spectral(adata, weighted_by_sd=True, sample_size=100,000)`, which uses nystrom to approximate the embedding.

Use all components when `weighted_by_sd=True` (this is the default). Otherwise, use the elbow method to select components.

## Batch correction

If batch label is available, perform batch correction using `sc.pp.mnn_correct` or `sc.pp.harmony`.
If you find potential batch labels, always confirm with the user which one to use.
