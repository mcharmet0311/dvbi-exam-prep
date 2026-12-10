"""Extract the text of PDFs into a .txt next to each one (cheap to read later).

    uv run tools/pdf_to_txt.py                # every PDF in the project
    uv run tools/pdf_to_txt.py path/to/x.pdf  # one file
"""
import sys
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]

files = [Path(p).resolve() for p in sys.argv[1:]] or sorted(
    p for p in ROOT.rglob("*.pdf") if ".venv" not in p.parts
)
for f in files:
    pages = PdfReader(f).pages
    text = "\n\n".join(f"--- page {i} ---\n{p.extract_text() or ''}" for i, p in enumerate(pages, 1))
    out = f.with_suffix(".txt")
    out.write_text(text, encoding="utf-8")
    print(f"{len(pages):3d} pages -> {len(text) / 1e3:6.1f} KB  {out.relative_to(ROOT)}")
