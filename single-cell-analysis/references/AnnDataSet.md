---
title: Creating AnnDataSet
description: Creating AnnDataSet from a set of AnnData objects
---

# Creating AnnDataSet

When you want to combine and deal with multiple h5ad files simultaniously, you can then use the AnnDataSet constructor to horizontally concatenate all AnnData objects.

AnnDataSet is just a special form of AnnData objects. It inherits most of the methods from AnnData. It carries its own annotations, such as obs, var, obsm, etc. Besides, it grants you the access to component AnnData objects as well, e.g., `dataset.adatas.obsm['matrix']`.

## Creation

```
import scatlas as sc

dataset = sc.AnnDataSet(
    adatas=[(name, adata) for name, adata in zip(names, adatas)],
    filename="dataset.h5ads",
)
```

When merging multiple h5ad files, it automatically stores sample names in `.obs['sample']`, indicating the origin of the cells.
Please make sure sample names are unique.
After merging, `.obs_names` are no longer garanteed to be unique, as some barcodes may be shared across experiments.
To make obs_names unique, concatenate `.obs_names` with the sample IDs found in `.obs['sample']`:

```
data.obs_names = [sa + ':' + bc for sa, bc in zip(data.obs['sample'], data.obs_names)]
```

## Save/Write

When the analysis is finished, the dataset needs to be closed using `.close()`. It can be later reopened by `sc.read_dataset`.
