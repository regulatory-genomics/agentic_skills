---
title: Data preprocessing workflow for single-cell ATAC-seq data
description: Data preprocessing workflow for single-cell ATAC-seq data
---

# Data preprocessing workflow for single-cell ATAC-seq data

The first step is to obtain the correct genome assembly. Confirm with the user about this information.
Once confirmed, use the same genome assembly throughout the entire workflow.
We will assume `sc.genome.hg38` to be the correct genome in this document. Please modify it accordingly in your case.

## Import data from fragment files

Use `sc.pp.import_fragments` to read and import data from fragment files. Example:

```
adata = sc.pp.import_fragments(
    fragment_file,
    chrom_sizes=sc.genome.hg38,
    file="data.h5ad",
    sorted_by_barcode=True,
)
```

Notes:

- chrom_sizes: ask for the genome assembly information if you don't have it.
- sorted_by_barcode: take a small sample (e.g., 1 million lines) of the file to determine if the fragment file has been sorted. If not, set this argument to False. If you're uncertain, just set it to True. The program will raise an error if it is not sorted.
- The function returned a scatlas's anndata object (different from the one from the python anndata package).

## Quality control

First compute the TSS enrichment (TSSe): sc.metrics.tsse(adata, sc.genome.hg38). Generate the plot using `sc.pl.tsse`.

Then use the following code snippet to compute median TSSe and median n_fragment:

```
import polars as pl

obs = adata.obs[:]
median_n_fragment, median_tsse = obs.filter(
    (pl.col("n_fragment") > 1000) & (pl.col("tsse") > 1)
).select(
    pl.col("n_fragment").median().alias("median_n_fragment"),
    pl.col("tsse").median().alias("median_tsse")
).row(0)
```

### Determine the TSSe threshold

- Typical threshold: TSSe >= 5.
- Low quality data (median_tsse < 5): TSSe >= 3.
- High quality data (meidan_tsse > 10): TSSe >= 7.

### Determine the n_fragment threshold

- If median_n_fragment > 10000, set n_fragment >= 5000. Otherwise, set n_fragment >= 1000.

### Cell filtering

Use: sc.pp.filter_cells(adata, {"n_fragment": (n_fragment_cutoff, 100000), "tsse": (tsse_cutoff, None)}).

## Create tiling matrix

Create cell by tile matrix using `sc.pp.add_tile_matrix` and perform feature selection.

Example:

```
sc.pp.add_tile_matrix(adata, bin_size=500)
sc.pp.select_features(adata, n_features=250000)
```

Determine bin_size and n_features based on median_n_fragment.
If median_n_fragment > 10,000, set bin_size to 500, and n_features to 250000. Otherwise, set bin_size to 5000, and n_features to 50000.

## Remove doublets

```
sc.pp.scrublet(adata)
sc.pp.filter_doublets(adata)
```

The `adata` now contains cells that pass QC and can be used in downstream analysis.
