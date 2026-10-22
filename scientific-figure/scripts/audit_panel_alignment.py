"""Small render-time Matplotlib panel alignment gate.

The helper intentionally requires explicit groups for non-trivial layouts. It
checks physical plot rectangles after the backend has drawn the final layout;
it does not replace visual inspection or a journal-specific audit.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable, Sequence


class PanelAlignmentError(ValueError):
    """Raised when a strict alignment gate finds a blocking problem."""


def _rect(ax, fig) -> dict[str, float]:
    box = ax.get_position()
    width_in, height_in = fig.get_size_inches()
    scale_x = width_in * 72.0
    scale_y = height_in * 72.0
    return {
        "left": box.x0 * scale_x,
        "right": box.x1 * scale_x,
        "bottom": box.y0 * scale_y,
        "top": box.y1 * scale_y,
        "width": box.width * scale_x,
        "height": box.height * scale_y,
    }


def _close(a: float, b: float, tolerance: float) -> bool:
    return abs(a - b) <= tolerance


def require_matplotlib_panel_alignment(
    fig,
    *,
    axes: Sequence | None = None,
    panel_ids: Sequence[str] | None = None,
    row_groups: Iterable[Sequence[str]] | None = None,
    column_groups: Iterable[Sequence[str]] | None = None,
    tolerance_pt: float = 1.5,
    strict: bool = True,
    json_out: str | Path | None = None,
) -> dict[str, object]:
    """Measure axes in points and check explicitly comparable groups."""
    fig.canvas.draw()
    chosen = list(axes if axes is not None else fig.axes)
    if panel_ids is None:
        panel_ids = [f"panel_{index + 1}" for index in range(len(chosen))]
    if len(panel_ids) != len(chosen):
        raise ValueError("panel_ids must have the same length as axes")
    rectangles = {name: _rect(ax, fig) for name, ax in zip(panel_ids, chosen)}
    rows = [list(group) for group in (row_groups or [])]
    columns = [list(group) for group in (column_groups or [])]
    failures: list[str] = []
    if len(chosen) <= 1:
        verdict = "NOT APPLICABLE"
    elif not rows and not columns:
        verdict = "NOT AUDITABLE"
    else:
        verdict = "PASS"
        for group in rows:
            missing = [name for name in group if name not in rectangles]
            if missing:
                failures.append(f"row group contains unknown panels: {missing}")
                continue
            reference = rectangles[group[0]]
            for name in group[1:]:
                current = rectangles[name]
                for key in ("top", "bottom", "height"):
                    if not _close(reference[key], current[key], tolerance_pt):
                        failures.append(
                            f"row group {group}: {key} differs for {name} "
                            f"({current[key]:.3f} vs {reference[key]:.3f} pt)"
                        )
        for group in columns:
            missing = [name for name in group if name not in rectangles]
            if missing:
                failures.append(f"column group contains unknown panels: {missing}")
                continue
            reference = rectangles[group[0]]
            for name in group[1:]:
                current = rectangles[name]
                for key in ("left", "right", "width"):
                    if not _close(reference[key], current[key], tolerance_pt):
                        failures.append(
                            f"column group {group}: {key} differs for {name} "
                            f"({current[key]:.3f} vs {reference[key]:.3f} pt)"
                        )
        if failures:
            verdict = "FIX BEFORE DELIVERY"
    report = {
        "verdict": verdict,
        "tolerance_pt": tolerance_pt,
        "panels": rectangles,
        "row_groups": rows,
        "column_groups": columns,
        "failures": failures,
    }
    if json_out is not None:
        output = Path(json_out)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if strict and failures:
        raise PanelAlignmentError("; ".join(failures))
    return report
