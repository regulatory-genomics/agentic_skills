---
title: Data preprocessing workflow for single-cell RNA-seq data
description: Data preprocessing workflow for single-cell RNA-seq data
---

# Data preprocessing workflow for single-cell RNA-seq data

We assume the input is a gene count matrix (cells × genes) with raw counts in `.X`.
If you start from fragment files (e.g., in a multiome experiment), first build the
gene count matrix as described below.

## Import data

Import a raw count matrix from a MatrixMarket (`.mtx`) file and store it as a
backed h5ad file:

```
adata = sc.read_mtx("counts.mtx", file="data.h5ad")
```

If the data is already an h5ad file, COPY the h5ad file to the result directory (VERY IMPORTANT!) and then
use `sc.read("data.h5ad")` instead. Use `sc.read_dataset` to open an `AnnDataSet` object.

For multiome data, build the gene activity matrix from the fragment file of the
ATAC side (see `references/scATAC-preprocess.md` for the fragment import step):

```
gene_data = sc.pp.make_gene_matrix(adata, sc.genome.hg38, file="rna.h5ad")
```

The returned object contains the gene count matrix and can be preprocessed
independently, following the steps below.

## Quality control

First compute the per-cell QC metrics: the number of detected genes (`n_genes`)
and the total number of counts (`n_counts`). If these columns are not present in
`.obs`, compute them:

```
import polars as pl
import numpy as np

n = adata.n_obs
n_genes = np.zeros(n, dtype=np.int64)
n_counts = np.zeros(n, dtype=np.int64)
for chunk, start, end in adata.X.chunked(1000):
    n_genes[start:end] = np.asarray((chunk > 0).sum(axis=1)).ravel()
    n_counts[start:end] = np.asarray(chunk.sum(axis=1)).ravel()
adata.obs = pl.DataFrame({"n_genes": n_genes, "n_counts": n_counts})
```

If the majority of cells has `n_genes < 20` (empty droplets), then perform cell calling first using:

```
sc.pp.call_cells(adata, use_rep='n_counts', inplace=True)
```

Then compute the median `n_genes` and median `n_counts` using:

```
obs = adata.obs[:]
median_n_genes, median_n_counts = obs.filter(
    pl.col("n_genes") > 20
).select(
    pl.col("n_genes").median().alias("median_n_genes"),
    pl.col("n_counts").median().alias("median_n_counts"),
).row(0)
```

### Determine the n_genes threshold

- Typical threshold: `n_genes >= 500`.
- Low-depth data (median_n_genes < 500): `n_genes >= 200`.
- Very sparse or shallow data (median_n_genes < 100): `n_genes >= 50`.

### Determine the n_counts upper bound

Cells with a total count far above the median are outliers, aggregates, or
doublets. Set the upper bound to about 10 times the median
(`n_counts <= 10 * median_n_counts`). If the count distribution is tight, a
smaller factor (e.g., 5) can be used.

### Cell filtering

Use: `sc.pp.filter_cells(adata, {"n_genes": (n_genes_cutoff, None), "n_counts": (None, n_counts_upper_cutoff)})`.

## Feature selection

Identify highly variable genes with the variance-stabilizing transformation:

```
sc.pp.find_variable_features(adata, n_features=2000)
```

Notes:

- The function expects raw counts in `.X`.
- With `inplace=True` (default), the per-feature statistics
  (`vst_mean`, `vst_variance`, `vst_variance_expected`,
  `vst_variance_standardized`), the boolean selection (`selected`), and the
  1-based rank (`highly_variable_rank`) are stored in `.var`.
- `n_features=2000` is a good default; use 3000 for atlas scale 
  data (> 1 million post-QC cells). `loess_span` (0.3) and `clip_max` (auto: `sqrt(n_cells)`) rarely
  need adjustment.
- If multiple datasets are merged into an `AnnDataSet` (see
  `references/AnnDataSet.md`), feature selection must be redone on the merged
  object, as it does not carry previously selected features.

## Normalzation

First save raw counts:

```
adata.layers['counts'] = adata.X[:]
```

Perform normalization and log1p transformation:

```
sc.pp.normalize_total(adata, log1p=True)
```

## Remove doublets

Scrublet simulates doublets from the observed count matrix, embeds observed and
simulated cells together, and assigns each cell a doublet probability and score:

```
sc.pp.scrublet(adata)
sc.pp.filter_doublets(adata)
```

Notes:

- By default, scrublet embeds the cells using the features selected in the
  previous step (`.var["selected"]`), consistent with the ATAC-seq workflow.
- `filter_doublets` removes cells whose `doublet_probability` exceeds the
  threshold (0.5 by default).
- For a list of AnnData objects, both functions process the objects in
  parallel.

## Dimension reduction

It is recommended to use `sc.tl.spectral` to perform dimension reduction on
scRNA-seq data. It works directly on the count matrix of the selected genes and
scales linearly with the number of cells, so no normalization is needed:

```
sc.tl.spectral(adata, n_comps=30, weighted_by_sd=True)
```

By default, the embedding is computed from the features marked in
`.var["selected"]` in the feature selection step.

For datasets with more than 1,000,000 cells, use
`sc.tl.spectral(adata, n_comps=30, weighted_by_sd=True, sample_size=100000)`,
which uses Nystrom to approximate the embedding.

Use all components when `weighted_by_sd=True` (this is the default). The
embedding is stored in `.obsm["X_spectral"]`.

## Batch correction

If batch labels are available, perform batch correction using `sc.pp.harmony`
or `sc.pp.mnc_correct` on the spectral embedding. See
`references/scATAC-dimension-reduction.md` for how to choose between them and
how to assess the correction with `sc.metrics.silhouette`.

## Next steps

The `adata` object now contains cells that pass QC and an embedding ready for
downstream analysis. Construct the nearest neighbor graph and cluster the cells
following `references/clustering.md`, using `use_rep="X_spectral"` for `sc.pp.knn`.
