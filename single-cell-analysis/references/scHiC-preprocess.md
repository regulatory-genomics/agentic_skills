---
title: Data preprocessing workflow for single-cell HiC data
description: Data preprocessing workflow for single-cell HiC data
---

# Data preprocessing workflow for single-cell HiC data

The first step is to obtain the correct genome assembly. Confirm with the user about this information.
Once confirmed, use the same genome assembly throughout the entire workflow.
We will assume `sc.genome.hg38` to be the correct genome in this document. Please modify it accordingly in your case.

## Import data from chromosome contact files

Use `sc.pp.import_contacts` to read and import data from contact files. Example:

```
adata = sc.pp.import_contacts(
    contact_file,
    chrom_sizes=sc.genome.hg38,
    file="data.h5ad",
    sorted_by_barcode=True,
)
```

Notes:

- chrom_sizes: ask for the genome assembly information if you don't have it.
- sorted_by_barcode: take a small sample (e.g., 1 million lines) of the file to determine if the fragment file has been sorted. If not, set this argument to False. If you're uncertain, just set it to True. The program will raise an error if it is not sorted.
- The function returned a scatlas's anndata object (different from the one from the python anndata package).

### Cell filtering

Perform feature selection using: sc.pp.select_features(adata, n_features=250000).
