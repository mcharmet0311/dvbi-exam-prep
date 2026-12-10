"""Convert the Quarto/reveal.js lecture HTML files into compact Markdown.

The HTML files are 4-9 MB each, almost all of it bundled JS/CSS and base64
images. This keeps only what matters for studying: slide titles, bullet text,
code blocks, tables and image alt-text (which in these decks describes the
diagram in detail). Images are also saved to `<lecture>_img/` so a specific
diagram can be opened when the alt-text isn't enough.

    uv run tools/html_to_md.py                 # convert every .html under course_material
    uv run tools/html_to_md.py path/to/x.html  # convert one file

Output: `<lecture>.md` next to the HTML file.
"""
import base64
import re
import sys
from pathlib import Path
from urllib.parse import unquote

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

ROOT = Path(__file__).resolve().parents[1]
SKIP = {"script", "style", "noscript", "button", "svg"}


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


class Converter:
    def __init__(self, html_path: Path):
        self.src = html_path
        self.img_dir = html_path.with_name(html_path.stem + "_img")
        self.slide = 0
        self.img_n = 0
        self.widgets: dict[str, int] = {}
        self.widget_notes: list[str] = []

    # --- images -------------------------------------------------------------
    def save_image(self, data_uri: str) -> str | None:
        m = re.match(r"data:image/([\w+]+);base64,(.*)", data_uri, re.S)
        if not m:
            return None
        ext = {"svg+xml": "svg", "jpeg": "jpg"}.get(m.group(1), m.group(1))
        self.img_n += 1
        self.img_dir.mkdir(exist_ok=True)
        name = f"s{self.slide:02d}_{self.img_n}.{ext}"
        (self.img_dir / name).write_bytes(base64.b64decode(m.group(2)))
        return f"{self.img_dir.name}/{name}"

    def image(self, el: Tag) -> str:
        alt = clean(el.get("alt") or el.get("aria-label") or "")
        uri = el.get("src") or el.get("data-src") or ""
        path = self.save_image(uri) if uri.startswith("data:") else uri
        return f"![{alt or 'image'}]({path})" if path else (f"[image: {alt}]" if alt else "")

    # --- interactive widgets (iframes with an inline data:text/html page) ---
    def iframe(self, el: Tag) -> str:
        src = el.get("src") or el.get("data-src") or ""
        label = clean(el.get("aria-label") or el.get("title") or "")
        name = el.get("name") or ""
        if not src.startswith("data:text/html"):
            return f"[embedded page: {src}]"
        html = unquote(src.split(",", 1)[1])
        if html not in self.widgets:  # the same page is often reused on many slides
            self.widgets[html] = len(self.widgets) + 1
            wdir = self.src.with_name(self.src.stem + "_widgets")
            wdir.mkdir(exist_ok=True)
            (wdir / f"widget{self.widgets[html]}.html").write_text(html, encoding="utf-8")
            # the author's top-of-file comment describes what the widget shows
            head = html.split("<body", 1)[0]
            notes = [clean(c) for c in re.findall(r"<!--(.*?)-->", head, re.S)]
            if notes:
                self.widget_notes.append(f"**widget{self.widgets[html]}:** " + " ".join(notes))
        ref = f"{self.src.stem}_widgets/widget{self.widgets[html]}.html"
        bits = [f"name={name}" if name else "", label]
        return f"[interactive widget ({', '.join(b for b in bits if b) or 'JS-rendered'}): {ref}]"

    # --- block rendering ----------------------------------------------------
    def table(self, el: Tag) -> str:
        rows = []
        for tr in el.find_all("tr"):
            cells = [clean(c.get_text(" ")).replace("|", "\\|") for c in tr.find_all(["th", "td"])]
            if cells:
                rows.append(cells)
        if not rows:
            return ""
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
        out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return "\n".join(out)

    def code(self, el: Tag) -> str:
        cls = " ".join(el.get("class", []))
        lang = next((l for l in ("sql", "python", "bash", "yaml", "dockerfile", "json", "r")
                     if re.search(rf"\b{l}\b", cls)), "")
        return f"```{lang}\n{el.get_text().rstrip()}\n```"

    def listing(self, el: Tag, depth: int = 0) -> str:
        lines = []
        for i, li in enumerate(el.find_all("li", recursive=False), 1):
            bullet = f"{i}." if el.name == "ol" else "-"
            sub = [c for c in li.children if isinstance(c, Tag) and c.name in ("ul", "ol")]
            for s in sub:
                s.extract()
            text = self.inline(li)
            lines.append(f"{'  ' * depth}{bullet} {text}")
            lines += [self.listing(s, depth + 1) for s in sub]
        return "\n".join(l for l in lines if l.strip())

    def inline(self, el: Tag) -> str:
        parts = []
        for c in el.children:
            if isinstance(c, Comment):
                continue
            if isinstance(c, NavigableString):
                parts.append(str(c))
            elif c.name in SKIP:
                continue
            elif c.name == "code":
                parts.append(f"`{c.get_text()}`")
            elif c.name in ("strong", "b"):
                parts.append(f"**{clean(c.get_text(' '))}**")
            elif c.name in ("em", "i"):
                parts.append(f"*{clean(c.get_text(' '))}*")
            elif c.name == "img":
                parts.append(self.image(c))
            elif c.name in ("pre", "table", "ul", "ol", "iframe"):
                parts.append("\n" + self.block(c) + "\n")
            else:
                parts.append(self.inline(c))
        return re.sub(r"[ \t]+", " ", "".join(parts)).strip()

    def block(self, el: Tag) -> str:
        if el.name in SKIP:
            return ""
        if el.name == "pre":
            return self.code(el)
        if el.name == "table":
            return self.table(el)
        if el.name in ("ul", "ol"):
            return self.listing(el)
        if el.name == "img":
            return self.image(el)
        if el.name == "iframe":
            return self.iframe(el)
        if el.name in ("h3", "h4", "h5") or "callout-title-container" in el.get("class", []):
            return f"**{clean(el.get_text(' '))}**"
        if el.name == "aside" and "notes" in el.get("class", []):
            return "> **Speaker notes:** " + clean(el.get_text(" "))
        if el.name in ("p", "figcaption", "blockquote", "span", "a", "strong", "em", "code"):
            return self.inline(el)
        # generic container (div, figure, ...): recurse into children
        out = []
        for c in el.children:
            if isinstance(c, Comment):
                continue
            if isinstance(c, NavigableString):
                if clean(c):
                    out.append(clean(c))
            else:
                b = self.block(c)
                if b:
                    out.append(b)
        return "\n\n".join(out)

    # --- whole document -----------------------------------------------------
    def run(self) -> str:
        soup = BeautifulSoup(self.src.read_text(encoding="utf-8", errors="ignore"), "lxml")
        slides = soup.select("div.slides > section") or soup.find_all("section")
        md = [f"# {clean(soup.title.get_text()) if soup.title else self.src.stem}",
              f"_Source: {self.src.name} — {len(slides)} slides_"]
        for sec in slides:
            # vertical sub-slides: reveal nests <section> inside <section>
            for s in (sec.find_all("section", recursive=False) or [sec]):
                self.slide += 1
                head = s.find(["h1", "h2"])
                title = clean(head.get_text(" ")) if head else ""
                if head:
                    head.decompose()
                body = self.block(s)
                body = re.sub(r"\n{3,}", "\n\n", body).strip()
                md.append(f"## {self.slide}. {title}".rstrip() + ("\n\n" + body if body else ""))
        if self.widget_notes:
            md.append("## Interactive widgets (JS-rendered; text not extractable statically)\n\n"
                      + "\n\n".join(self.widget_notes))
        return "\n\n".join(md) + "\n"


def main(paths: list[str]) -> None:
    files = [Path(p).resolve() for p in paths] or sorted((ROOT / "course_material").rglob("*.html"))
    for f in files:
        out = f.with_suffix(".md")
        text = Converter(f).run()
        out.write_text(text, encoding="utf-8")
        print(f"{f.stat().st_size / 1e6:6.1f} MB -> {len(text) / 1e3:6.1f} KB  {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
