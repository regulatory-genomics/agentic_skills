# Global Python figure defaults

Use the project profile for domain colors and ordering. This file only defines
generic publication behavior:

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans", "Liberation Sans"],
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "font.size": 7,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.8,
    "legend.frameon": False,
})
```

Use `finalize_static_figure` for deterministic vector/raster output and a
sha256 manifest. For large annotated heatmaps, delegate layout details to the
project's PyComplexHeatmap skill instead of reimplementing it here.

Default guidance, not a universal hard gate:

- 300 dpi for ordinary raster previews;
- 600 dpi for dense raster submission panels when required;
- SVG/PDF for editable text and line work;
- final body text generally 7–9 pt for dense journal figures, with a rendered
  glyph floor checked against the target journal.
