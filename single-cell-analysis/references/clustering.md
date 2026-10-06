---
title: Cell clustering workflow
description: Cell clustering workflow
---

# Cell clustering workflow

At this stage, cell embedding should have been done either using `sc.tl.spectral` or `sc.tl.pca`.
You can verify this by checking the existence of `X_spectral`, `X_pca` or batch corrected version of them.

## K nearest neighbor graph construction

Construct the kNN graph using `sc.pp.knn`.

## Perform clustering

Clusters are identified using `sc.tl.leiden`.

## Visualize clusters

```
sc.tl.umap(adata)
sc.pl.umap(adata, color='leiden', save_fig='umap_leiden.pdf')
```

## Assess cluster quality

