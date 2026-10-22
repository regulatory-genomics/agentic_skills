"""Small, backend-local helpers for static Matplotlib scientific figures."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Iterable


def apply_publication_style(font_size: float = 7.0, axes_linewidth: float = 0.8) -> None:
    import matplotlib as mpl

    mpl.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans", "Liberation Sans"],
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "font.size": font_size,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.linewidth": axes_linewidth,
            "legend.frameon": False,
        }
    )


def add_panel_label(ax, label: str, *, fontsize: float = 8, color: str = "black"):
    """Add a small bold label at a fixed physical offset from the axes."""
    from matplotlib.transforms import ScaledTranslation

    offset = ScaledTranslation(-4 / 72, 3 / 72, ax.figure.dpi_scale_trans)
    return ax.text(
        0,
        1,
        label,
        transform=ax.transAxes + offset,
        ha="left",
        va="bottom",
        fontsize=fontsize,
        fontweight="bold",
        color=color,
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def finalize_static_figure(
    fig,
    output_stem: str | Path,
    *,
    formats: Iterable[str] = ("svg", "pdf", "png"),
    dpi: int = 300,
    bbox_inches: str = "tight",
    close: bool = True,
) -> dict[str, object]:
    """Save promised outputs and write a compact hash manifest."""
    from matplotlib import pyplot as plt

    stem = Path(output_stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    fig.canvas.draw()
    saved: list[Path] = []
    for fmt in formats:
        fmt = fmt.lower().lstrip(".")
        path = stem.with_suffix(f".{fmt}")
        kwargs = {"bbox_inches": bbox_inches}
        if fmt in {"png", "tif", "tiff", "jpg", "jpeg"}:
            kwargs["dpi"] = dpi
        fig.savefig(path, **kwargs)
        saved.append(path)
    manifest = {
        "stem": str(stem),
        "formats": [p.suffix.lstrip(".") for p in saved],
        "dpi_for_raster": dpi,
        "files": [
            {"path": str(path), "bytes": path.stat().st_size, "sha256": _sha256(path)}
            for path in saved
        ],
    }
    stem.with_suffix(".outputs.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    if close:
        plt.close(fig)
    return manifest
