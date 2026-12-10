#!/usr/bin/env python3
"""Pad PDF page margins (preserving original scale and content) for tablet annotation.

Designed for students annotating lecture slides or problem sheets on a tablet (e.g., adding
40% blank canvas on the right side while keeping the original page scale unchanged).
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

import pymupdf


def pad_pdf(
    source: Path,
    target: Path,
    *,
    right_ratio: float = 0.4,
    right_pt: float | None = None,
    left_pt: float = 0.0,
    top_pt: float = 0.0,
    bottom_pt: float = 0.0,
) -> int:
    """Copy each PDF page onto a widened page without scaling original content."""
    if not source.is_file():
        raise FileNotFoundError(f"Input PDF not found: {source}")
    if right_ratio < 0 or (right_pt is not None and right_pt < 0):
        raise ValueError("Right padding must be non-negative.")
    if min(left_pt, top_pt, bottom_pt) < 0:
        raise ValueError("Padding offsets must be non-negative.")

    with pymupdf.open(source) as src_doc:
        out_doc = pymupdf.open()
        for index, page in enumerate(src_doc):
            orig = page.rect
            extra_right = right_pt if right_pt is not None else orig.width * right_ratio
            new_w = orig.width + left_pt + extra_right
            new_h = orig.height + top_pt + bottom_pt
            new_page = out_doc.new_page(width=new_w, height=new_h)
            target_rect = pymupdf.Rect(
                left_pt,
                top_pt,
                left_pt + orig.width,
                top_pt + orig.height,
            )
            new_page.show_pdf_page(target_rect, src_doc, index)
        target.parent.mkdir(parents=True, exist_ok=True)
        out_doc.save(target, garbage=3, deflate=True)
        return len(out_doc)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Add blank annotation margins to PDF pages without scaling original content."
    )
    parser.add_argument("input", type=Path, help="Source PDF path")
    parser.add_argument("output", type=Path, help="Output widened PDF path")
    parser.add_argument(
        "--right-ratio",
        type=float,
        default=0.4,
        help="Blank right margin as a fraction of original page width (default: 0.4)",
    )
    parser.add_argument("--right-pt", type=float, default=None, help="Fixed right margin in PDF points")
    parser.add_argument("--left-pt", type=float, default=0.0, help="Fixed left margin in PDF points")
    parser.add_argument("--top-pt", type=float, default=0.0, help="Fixed top margin in PDF points")
    parser.add_argument("--bottom-pt", type=float, default=0.0, help="Fixed bottom margin in PDF points")
    args = parser.parse_args(argv)

    pages = pad_pdf(
        args.input,
        args.output,
        right_ratio=args.right_ratio,
        right_pt=args.right_pt,
        left_pt=args.left_pt,
        top_pt=args.top_pt,
        bottom_pt=args.bottom_pt,
    )
    print(f"Wrote {pages} widened page(s) to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
