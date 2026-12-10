"""Tests for tools/pad_pdf_margin.py."""
from __future__ import annotations

from pathlib import Path
import sys
import tempfile

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from pad_pdf_margin import pad_pdf  # noqa: E402


def test_pad_pdf_preserves_text_and_widens_page():
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        src = tmp_dir / "input.pdf"
        dst = tmp_dir / "widened.pdf"

        doc = pymupdf.open()
        p1 = doc.new_page(width=595.0, height=842.0)
        p1.insert_text((72, 100), "Chapter 3 Practice Sheet", fontsize=14)
        p2 = doc.new_page(width=595.0, height=842.0)
        p2.insert_text((72, 100), "Problem 2: Evaluate limit", fontsize=14)
        doc.save(src)
        doc.close()

        count = pad_pdf(src, dst, right_ratio=0.4, top_pt=20.0)
        assert count == 2
        with pymupdf.open(dst) as out:
            assert len(out) == 2
            assert abs(out[0].rect.width - 595.0 * 1.4) < 0.01
            assert abs(out[0].rect.height - 862.0) < 0.01
            assert "Chapter 3 Practice Sheet" in out[0].get_text()
            assert "Problem 2: Evaluate limit" in out[1].get_text()


if __name__ == "__main__":
    test_pad_pdf_preserves_text_and_widens_page()
    print("PASS test_pad_pdf_preserves_text_and_widens_page")
