#!/usr/bin/env python3
"""Dependency-light source preflight for static scientific figures."""

from __future__ import annotations

import argparse
import ast
import re
from pathlib import Path


def finding(level: str, check: str, message: str) -> tuple[str, str, str]:
    return level, check, message


def validate_python(path: Path) -> list[tuple[str, str, str]]:
    source = path.read_text(encoding="utf-8-sig")
    rows: list[tuple[str, str, str]] = []
    try:
        ast.parse(source)
        rows.append(finding("PASS", "syntax", "Python source parses"))
    except SyntaxError as exc:
        rows.append(finding("FAIL", "syntax", f"Python syntax error: {exc}"))
        return rows
    checks = [
        (r"Arial|Helvetica|DejaVu Sans|Liberation Sans|sans-serif", "font", "publication-safe sans-serif family"),
        (r"svg\.fonttype[^\n]*(?:none|'none'|\"none\")", "svg-text", "editable SVG text"),
        (r"pdf\.fonttype[^\n]*(?:42)", "pdf-text", "editable PDF text"),
        (r"\.svg", "svg-export", "SVG export"),
        (r"\.pdf", "pdf-export", "PDF export"),
        (r"\.png|\.tiff?|dpi\s*[:=]", "raster-export", "raster export or explicit DPI"),
    ]
    for pattern, check, label in checks:
        rows.append(finding("PASS" if re.search(pattern, source, re.I) else "FAIL", check, label if re.search(pattern, source, re.I) else f"missing {label}"))
    if re.search(r"cmap\s*=\s*['\"](?:jet|rainbow|hsv)['\"]|plt\.cm\.(?:jet|rainbow|hsv)", source, re.I):
        rows.append(finding("FAIL", "colormap", "jet/rainbow/hsv is not allowed for scientific encoding"))
    else:
        rows.append(finding("PASS", "colormap", "no unsafe rainbow colormap detected"))
    if re.search(r"np\.random\.(?:choice|normal|uniform|rand|randn)|\.sample\(", source):
        rows.append(finding("WARN", "sampling", "sampling or simulated values detected; verify production provenance"))
    else:
        rows.append(finding("PASS", "sampling", "no high-confidence sampling call detected"))
    if len(re.findall(r"add_subplot|plt\.subplots|subplot_mosaic|add_gridspec", source)) >= 2:
        if re.search(r"alignment|panel", source, re.I):
            rows.append(finding("WARN", "multipanel", "multi-panel source detected; confirm render-time alignment"))
        else:
            rows.append(finding("WARN", "multipanel", "multi-panel source detected without an obvious alignment helper"))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    rows = validate_python(args.source)
    for level, check, message in rows:
        print(f"[{level}] {check}: {message}")
    failures = sum(level == "FAIL" for level, _, _ in rows)
    warnings = sum(level == "WARN" for level, _, _ in rows)
    print(f"summary: {len(rows) - failures - warnings} pass, {warnings} warn, {failures} fail")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
