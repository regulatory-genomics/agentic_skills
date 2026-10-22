---
name: scientific-figure
description: Use when creating, revising, auditing, or exporting static data-driven scientific figures, publication plots, manuscript panels, heatmaps, embeddings, or multi-panel figures. Trigger for figure-making, paper figures, publication-quality plots, SVG/PDF/PNG/TIFF export, panel layout, figure legends, or visual QA; use this even when the user only says “make a plot” for a scientific result.
---

# Scientific Figure

Adapted from [nature-skills](https://github.com/Yuan1z0825/nature-skills).

Use this as the global workflow for static, data-driven scientific figures. It
is a claim-first and evidence-first skill, not a decorative plotting theme.
The chart must make the scientific conclusion clear, traceable, and reviewable.

## Scope

This skill covers:

- static Python or R plots;
- manuscript figures and labelled multi-panel composites;
- heatmaps, embeddings, distributions, trends, bars, scatter plots, locus or
  image panels when the plotted content is data-driven;
- reproducible export and rendered QA.

It does not cover interactive dashboards, web-first visualizations, or
AI-generated graphical abstracts and mechanism schematics.

## Layering

Apply rules in this order:

1. User request and target-journal requirements.
2. This global scientific-figure contract.
3. A project profile such as `macrophage-figure`.
4. An assay/backend execution skill such as `using-pycomplexheatmap`,
   `using-higlass-webapp`, or `using-igv-webapp`.

Project and assay skills may tighten these rules, but may not silently weaken
data integrity, provenance, or final-render QA.

## Operating workflow

### 1. Write the figure contract before drawing

Record, in working notes or a run manifest:

```text
Core conclusion:
Results-level question:
Figure archetype:
Backend:
Target journal / final physical size:
Panel map and unique evidence role:
Hero evidence:
Controls / orthogonal validation / boundary:
Replicate unit and uncertainty:
Source-data files:
Transformations and exclusions:
Reviewer risk:
```

Use one figure-level claim as the default. A panel must add a distinct
inferential step; a second metric or a prettier restatement is not automatically
an independent panel.

### 2. Select an archetype

Choose the smallest suitable structure:

- `quantitative-grid`: comparable numerical panels;
- `schematic-led-composite`: setup or workflow plus supporting data;
- `image-plate-plus-quant`: representative image plus measurement;
- `asymmetric-mixed-modality`: one evidence panel is intentionally dominant.

If a project profile provides more specific archetypes, use that profile.
Prefer a hero panel when evidence has unequal importance; do not force a
dashboard of equal-sized subplots.

### 3. Preserve data meaning

- Define what one point, row, column, cell, or track represents.
- Preserve all observations unless an exclusion has a scientific or statistical
  reason; record before/after counts and the reason.
- Distinguish biological and technical replicates, pairing, batches, and
  aggregation levels.
- Keep units, transformations, normalization, color limits, and uncertainty
  definitions explicit and comparable across panels.
- Save the exact plotted tables or matrices when they are not recoverable from
  a canonical input.

### 4. Use a restrained, semantic visual system

- Keep one mapping from category/condition to color across all panels.
- Prefer one neutral family, one signal family, and a sparse accent family.
- Do not use `jet`, `rainbow`, or `hsv` for scientific encoding.
- Use direct labels when spatial identity is stable; otherwise use one shared,
  frameless legend rather than repeated legends.
- Keep ordinary plots white; use black only for image-plate contexts.
- Use small bold lowercase panel labels with fixed physical offsets.

### 5. Render and audit

For a manuscript figure, prefer editable SVG/PDF text and a raster preview.
Use the bundled helpers when practical:

```python
from pathlib import Path
from figure_style import apply_publication_style, finalize_static_figure

apply_publication_style()
# draw using the selected backend
finalize_static_figure(fig, Path("result/figure"), formats=("svg", "pdf", "png"))
```

Run the helper from the installed skill's `scripts/` directory (or add that
directory to `PYTHONPATH`) and run source preflight before claiming completion:

```bash
python <scientific-figure>/scripts/validate_figure.py figure.py
python <scientific-figure>/scripts/audit_outputs.py result/figure --formats svg,pdf,png
```

For two or more comparable panels, call `require_matplotlib_panel_alignment`
from `scripts/audit_panel_alignment.py` after the final layout change and
before export. Provide explicit comparable row/column groups for nested or
asymmetric layouts. Inspect the final physical-size PDF/SVG/PNG panel by panel;
automated checks cannot prove legibility, salience, scientific correctness, or
that uncertainty covers every comparable panel.

## Backend rule

Use the language already established by the input workflow. If the task is
ambiguous, prefer the project's established backend; otherwise ask once before
drawing. Do not use another language to make a visual fallback or preview.

## Output bundle

For substantive figures, deliver as applicable:

- plotting source and exact command;
- source-data table/matrix and sample/feature manifest;
- editable SVG or PDF;
- PNG/TIFF preview at the requested final size and resolution;
- figure contract, caption/statistics notes, and QA reports;
- hashes or a compact provenance manifest.

## References

Read only the relevant files when needed:

- `references/figure-contract.md` for claim/panel planning;
- `references/evidence-architecture.md` for multi-panel reasoning;
- `references/qa-contract.md` for export and rendered QA;
- `references/python-style.md` for the global Python defaults and helper API.
