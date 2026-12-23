---
name: single-cell-genomics-data-analysis
description: |
  Local scATLAS pipeline to analyze single-cell genomic dataset such as RNA-seq, ATAC-seq, HiC, and multiome data.
license: MIT
metadata:
  author: "Kai Zhang <zhangkai33@westlake.edu.cn>"
---

# Analyzing single-cell genomic datasets

## Instructions

This skill uses the `scatlas` package to perform analysis on single-cell genomc datasets. 
The `scatlas` package and its dependencies is installed in the virtual environment in the "scripts" directory (relative to this skill's base directory).

You should import the package using `import scatlas as sc`.
Save the scripts for reproducibility.

## Single-file workflow

Use this workflow for analyzing each single data file (from one experiment).

1. Determine the input data types, e.g., gene count matrix, fragment files.
2. Perform appropriate preprocessing, such as qc and cell filtering, to input data if needed.
3. Perform dimension reduction.
4. Construct nearest neighbor graph using low-dimensional embedding and perform clustering.

## Multi-file workflow

Use this workflow if multiple files (from multiple experiments) need to be analyzed together.

1. Analyze each file independently following Step 1-2 of `Single-file workflow`. Most of the preprocessing functions can process multiple files in parallel. Feed a list of input files to those functions when appropriate.
2. Construct AnnDataSet using all h5ad files from the previous step.
3. Redo feature selection as AnnDataSet does not carry previously selected features.
4. Perform dimension reduction.
5. Construct nearest neighbor graph using low-dimensional embedding and perform clustering.

## Routing: which document to read

Read only the documents relevant to the current task. Paths are relative to
this skill's base directory.

### Preprocessing

| Task | Read |
| --- | --- |
| scRNA-seq preprocessing workflow | references/scRNA-preprocess.md |
| scATAC-seq preprocessing workflow | references/scATAC-preprocess.md |
| scATAC-seq or scHiC dimension reduction | references/scATAC-dimension-reduction.md |
| scHiC preprocessing workflow | references/scHiC-preprocess.md |
| Cell clustering | references/clustering.md |
| Cell integration / label transfer | references/integration.md |
| Creating AnnDataSet | references/AnnDataSet.md |

## Output Structure

This is just an example. Available files may vary.

```text
output_directory/
├── report.md
├── result.json
├── figures/
│   ├── qc.png
│   ├── umap_leiden.png
│   └── marker_dotplot.png
├── tables/
│   ├── cluster_summary.csv
│   ├── markers_top.csv
│   ├── markers_top.tsv
│   ├── doublet_summary.csv      # only when doublet detection is enabled
│   ├── cluster_annotations.csv  # only when annotation is enabled
│   ├── contrastive_markers_full.csv              # only when dataset-level contrasts are enabled
│   ├── contrastive_markers_top.csv               # only when dataset-level contrasts are enabled
│   ├── within_cluster_contrastive_markers_full.csv  # only when within-cluster contrasts are enabled
│   └── within_cluster_contrastive_markers_top.csv   # only when within-cluster contrasts are enabled
└── reproducibility/
    ├── commands.sh
    ├── environment.yml
    └── checksums.sha256
```

## Dependencies

- scatlas >=0.1.0 — the core analytical framework in Python
