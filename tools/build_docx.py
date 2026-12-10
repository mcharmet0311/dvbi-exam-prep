"""Build one Word document from a folder of Markdown files (one file = one chapter on a new page).

    uv run tools/build_docx.py env "cheatsheets_and_exam_prep/0 Setup/Environment guide.docx" "Exam environment guide"

Sources: tools/docs_src/<folder>/*.md, in name order. Supported Markdown: #, ## and ### headings,
paragraphs, - bullets, 1. numbers, - [ ] checkboxes, | tables |, ``` code blocks ```,
**bold**, *italic*, `code`.
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
FONT, MONO = "Calibri", "Consolas"
ACCENT = RGBColor(0x1F, 0x4E, 0x79)


def shade(el, fill: str) -> None:
    """Background colour for a paragraph (pPr) or a table cell (tcPr)."""
    pr = el.get_or_add_pPr() if hasattr(el, "get_or_add_pPr") else el.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    pr.append(shd)


def add_inline(par, text: str, bold: bool = False) -> None:
    text = text.replace("\\|", "|")
    for tok in re.split(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)", text):
        if not tok:
            continue
        if tok.startswith("**"):
            add_inline(par, tok[2:-2], bold=True)  # bold may contain `code`
            continue
        elif tok.startswith("`"):
            r = par.add_run(tok[1:-1]); r.font.name = MONO; r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(0x8B, 0x1A, 0x1A)
        elif tok.startswith("*") and len(tok) > 2:
            r = par.add_run(tok[1:-1]); r.italic = True
        else:
            r = par.add_run(tok)
        if bold:
            r.bold = True


def split_row(line: str) -> list[str]:
    cells = re.split(r"(?<!\\)\|", line.strip())  # split on | but not on an escaped \|
    return [c.strip() for c in cells[1:-1]]


def add_table(doc, rows: list[list[str]]) -> None:
    width = max(len(r) for r in rows)
    t = doc.add_table(rows=0, cols=width)
    t.style = "Table Grid"
    for i, row in enumerate(rows):
        cells = t.add_row().cells
        for j in range(width):
            p = cells[j].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            add_inline(p, row[j] if j < len(row) else "", bold=(i == 0))
            for r in p.runs:
                r.font.size = Pt(9.5) if r.font.name != MONO else Pt(9)
            if i == 0:
                shade(cells[j]._tc, "DCE6F0")
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_code(doc, lines: list[str]) -> None:
    for i, line in enumerate(lines):
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(4 if i == 0 else 0)
        pf.space_after = Pt(4 if i == len(lines) - 1 else 0)
        pf.left_indent = Cm(0.3)
        r = p.add_run(line or " ")
        r.font.name = MONO
        r.font.size = Pt(9.5)
        shade(p._p, "F2F2F2")


def convert(doc, md: str) -> None:
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("```"):
            block = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i].rstrip())
                i += 1
            add_code(doc, block)
        elif s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                if not re.fullmatch(r"\|?[\s:|-]+\|?", lines[i].strip()):
                    rows.append(split_row(lines[i]))
                i += 1
            add_table(doc, rows)
            continue
        elif s.startswith("# "):
            doc.add_heading(s[2:], level=1)
        elif s.startswith("## "):
            doc.add_heading(s[3:], level=2)
        elif s.startswith("### "):
            doc.add_heading(s[4:], level=3)
        elif s.startswith("- [ ] "):
            p = doc.add_paragraph(style="List Paragraph")
            add_inline(p, "☐  " + s[6:])
            p.paragraph_format.space_after = Pt(1)
        elif s.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, s[2:])
            p.paragraph_format.space_after = Pt(1)
        elif re.match(r"\d+\. ", s):
            # numbers written as text: Word's "List Number" keeps counting across the whole document
            num, rest = s.split(". ", 1)
            p = doc.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent, pf.first_line_indent, pf.space_after = Cm(0.63), Cm(-0.63), Pt(1)
            pf.tab_stops.add_tab_stop(Cm(0.63))
            add_inline(p, f"{num}.\t{rest}")
        elif s:
            add_inline(doc.add_paragraph(), s)
        i += 1


def build(folder: str, out: str, title: str) -> Path:
    files = sorted((ROOT / "tools" / "docs_src" / folder).glob("*.md"))
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Cm(2))

    st = doc.styles
    st["Normal"].font.name = FONT
    st["Normal"].font.size = Pt(11)
    st["Normal"].paragraph_format.space_after = Pt(4)
    for name, size in (("Title", 24), ("Heading 1", 17), ("Heading 2", 12.5), ("Heading 3", 11)):
        f = st[name].font
        f.name, f.size, f.bold, f.color.rgb = FONT, Pt(size), True, ACCENT
        pf = st[name].paragraph_format
        pf.space_before, pf.space_after, pf.keep_with_next = Pt(10 if name != "Title" else 0), Pt(4), True

    doc.add_paragraph(title, style="Title")
    p = doc.add_paragraph()
    add_inline(p, "Contents (in Word: View → Navigation Pane to jump to a chapter):")
    for f in files:
        first = f.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        doc.add_paragraph(first, style="List Bullet").paragraph_format.space_after = Pt(1)
    note = doc.add_paragraph()
    r = note.add_run("Generated file: the sources are in tools/docs_src/" + folder + ". Ask Claude for changes; "
                     "edits made directly in Word are lost at the next rebuild.")
    r.italic, r.font.size, r.font.color.rgb = True, Pt(9), RGBColor(0x70, 0x70, 0x70)

    for n, f in enumerate(files):
        if n:  # the first chapter shares the page with the contents
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        convert(doc, f.read_text(encoding="utf-8"))

    path = ROOT / out
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)
    return path


if __name__ == "__main__":
    folder, out, title = sys.argv[1:4]
    print("wrote", build(folder, out, title))
